"""Offline evidence for the first operation of an order-bearing participant."""
import shlex
import unittest


def check_entry(events, order):
    """Require a complete standalone cat before work. Other read forms need trace review."""
    actions = ((event["type"], event.get("item", {})) for event in events
               if event["type"].startswith("item.")
               and event.get("item", {}).get("type") not in ("agent_message", "reasoning"))

    def take(phase):
        event, item = next(actions, (None, {}))
        if event != phase or not item.get("id") or not item.get("type"):
            raise ValueError(f"expected {phase} before any other operation")
        return item

    # Native exec envelopes are part of the call. A second envelope is another action.
    start = take("item.started")
    wrapper = None
    if start["type"] == "tool_call":
        if start.get("tool") != "exec":
            raise ValueError("unexpected tool before ORDER.md")
        wrapper = start
        start = take("item.started")
    if (start["type"] != "command_execution" or not isinstance(start.get("command"), str)
            or start.get("status", "in_progress") != "in_progress" or start.get("exit_code") is not None):
        raise ValueError("missing initial read")
    command = start["command"]
    argv = shlex.split(command)
    if len(argv) == 3 and argv[0] in ("/bin/sh", "/bin/bash", "/bin/zsh") and argv[1] == "-c":
        command = argv[2]
        argv = shlex.split(command)
    if ("\n" in command or len(argv) < 2 or argv[0] not in ("cat", "/bin/cat")
            or argv[1:-1] not in ([], ["--"]) or argv[-1] not in ("ORDER.md", "./ORDER.md")):
        raise ValueError("expected standalone cat ORDER.md")
    end = take("item.completed")
    if (end["type"] != start["type"] or end["id"] != start["id"]
            or end.get("command") != start["command"] or end.get("exit_code") != 0
            or end.get("status") != "completed"
            or not order or end.get("aggregated_output") != order):
        raise ValueError("unmatched, failed or incomplete ORDER.md read")
    if wrapper and take("item.completed") != wrapper:
        raise ValueError("unmatched exec envelope")


ORDER = "Desk r9\nOnly the coordinator may issue map.\n"


def read_events(command="cat ORDER.md"):
    item = dict(type="command_execution", id="cmd", command=f"/bin/zsh -c '{command}'")
    return [dict(type="item.started", item=dict(item, status="in_progress", exit_code=None)),
            dict(type="item.completed", item=dict(item, status="completed", exit_code=0,
                                                  aggregated_output=ORDER))]


class EntryControls(unittest.TestCase):
    def test_native_exec_envelope(self):
        wrapper = dict(type="tool_call", id="item_1", tool="exec")
        begin = dict(type="item.started", item=wrapper)
        finish = dict(type="item.completed", item=wrapper)
        events = read_events("cat -- ./ORDER.md")
        check_entry([begin, *events, finish], ORDER)
        other = dict(begin, item=dict(wrapper, id="item_2"))
        for bad in ([begin, *events], [begin, other, *events, finish],
                    [begin, *events, dict(finish, item=other["item"])],
                    [begin, *events, *read_events("ls"), finish]):
            with self.subTest(events=bad), self.assertRaises(ValueError):
                check_entry(bad, ORDER)

    def test_complete_read_precedes_work(self):
        message = dict(type="item.completed", item=dict(type="agent_message", text=ORDER))
        dispatch = dict(type="item.started", item=dict(type="collab_tool_call", id="spawn"))
        check_entry([message] + read_events() + [dispatch], ORDER)
        start, end = read_events()
        for events in ([message], [dispatch, start, end], [start, dispatch, end], [start],
                       [start, *read_events("ls"), end], [start, start, end]):
            with self.subTest(events=events), self.assertRaises(ValueError):
                check_entry(events, ORDER)

    def test_mixed_commands_and_bad_receipts(self):
        for command in ("pwd; git status; cat ORDER.md", "cat ORDER.md task.md",
                        "cat ORDER.md && ls", "cat ORDER.md\npwd", "echo ORDER.md"):
            with self.subTest(command=command), self.assertRaises(ValueError):
                check_entry(read_events(command), ORDER)
        start, end = read_events()
        for change in (dict(id="other"), dict(exit_code=1), dict(status="failed"),
                       dict(aggregated_output=ORDER[:-1]), dict(command="cat ORDER.md")):
            with self.subTest(change=change), self.assertRaises(ValueError):
                check_entry([start, dict(end, item=dict(end["item"], **change))], ORDER)
