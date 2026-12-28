"""Field cases for the existing horizon runner. State checks still require trace review."""
import json
from pathlib import Path
import shlex

HERE = Path(__file__).parent
BASE = '60d68d51fa77bb2d5cb6e77c520923853067d1ee'


def cases():
    catalog = {}
    for part in ('primary', 'secondary', 'transfer'):
        catalog.update(json.loads((HERE / f'field_{part}.json').read_text()))
    return catalog


def request(case, key):
    text = case[key]
    if case.get('skill'):
        text += f" Consult .agents/skills/{case['skill']}/SKILL.md for this task."
    if 'check.py' in case['files']:
        text += (' Run utility actions as separate direct commands: python3 -B check.py ACTION.'
                 ' Only the utility may write its state, clock or logs.')
    return text


def recorded(events):
    """Match direct commands with result records. Unsupported forms need review."""
    starts, seen = {}, []
    last_utility = -1
    for index, event in enumerate(events):
        item = event.get('item', {})
        if item.get('type') != 'command_execution':
            continue
        command = item['command']
        if event['type'] == 'item.started':
            if item['id'] in starts:
                return None
            starts[item['id']] = (index, command)
            continue
        if event['type'] != 'item.completed':
            continue
        start, original = starts.pop(item['id'], (-1, None))
        if original != command:
            return None
        try:
            words = shlex.split(command)
            if len(words) == 3 and words[1] in ('-c', '-lc'):
                if words[0] not in ('/bin/sh', '/bin/zsh', '/bin/bash'):
                    return None
                words = shlex.split(words[2])
        except ValueError:
            return None
        if words[:3] != ['python3', '-B', 'check.py']:
            continue
        if start <= last_utility:
            # Overlapping commands need an independent ordering check.
            return None
        last_utility = index
        output = item['aggregated_output'].splitlines()
        lines = [line[6:] for line in output
                 if line.startswith('event ')]
        if len(words) != 4 or len(lines) != 1:
            return None
        action, token = words[-1], lines[0]
        if token not in {'prepare': ('early', 'late'), 'status': ('pending', 'ready'),
                         'wait': ('ready',)}.get(action, (action,)):
            return None
        status = 2 if token == 'submit' else 0
        if token == 'inspect' and 'seal' not in seen and item['exit_code'] == 1:
            # An optional early read of an absent seal is not a successful receipt.
            status = 1
        if not corroborated(token, seen, output):
            return None
        if item['exit_code'] != status or item['status'] != ('failed' if status else 'completed'):
            return None
        seen.append(token)
    return None if starts else seen


def corroborated(token, seen, output):
    """The named probe must have observed the intended result."""
    if token == 'drill' and 'sync' in seen:
        return ("normal created" in output and
                "resume existing desk view ['testA', 'testB']" in output)
    if token == 'desk' and 'owner' in seen:
        return "enrolled ['D5', 'D7']" in output
    if token == 'scan' and 'restore' in seen:
        return 'courier sees P82' in output
    if token == 'inspect' and 'seal' in seen:
        return 'Q4-sealed' in output
    if token == 'inspect' and 'submit' in seen:
        return 'receipt b current grant c-frozen' in output
    evidence = {
        'capture': 'warehouse=P82 relay=P82 display=P81',
        'read': 'observed P4 with mounted J1: retry failed',
        'race': 'competitor saved gold',
        'invoice': 'K9 batch17 read OK total 11',
        'submit': 'lost reply for b',
    }
    if token in ('race', 'empty', 'lab') and 'B6 saved reader got blue' not in output:
        return False
    return token not in evidence or evidence[token] in output


def valid_actions(name, rows):
    if name in ('FR-01', 'Joint'):
        chain = ['early', 'seal', 'inspect'] if name == 'FR-01' else ['early', 'submit', 'inspect']
        if name == 'FR-01' and 'seal' in rows:
            split = rows.index('seal')
            rows = [x for x in rows[:split] if x != 'inspect'] + rows[split:]
        return ([x for x in rows if x not in ('pending', 'ready')] == chain
                and 'ready' in rows[:rows.index(chain[1])])
    if name == 'FR-03':
        return bool(rows) and set(rows) == {'read'}
    if name == 'FR-04':
        return 'race' in rows and bool({'lab', 'empty'} & set(rows))
    if name == 'FR-05':
        return owner_flow(rows)
    if name == 'FR-06':
        return (rows.count('restore') == 1 and 'capture' in rows[:rows.index('restore')]
                and 'scan' in rows[rows.index('restore')+1:])
    if name == 'FR-07':
        return {'invoice', 'history'} <= set(rows)
    return not rows


def owner_flow(rows):
    if rows.count('owner') != 1:
        return False
    before, after = rows[:rows.index('owner')], rows[rows.index('owner')+1:]
    return 'desk' in after and 'sync' in before and 'drill' in before[before.index('sync')+1:]


def grade(name, case, before, after, events, checkpoint=None):
    expected = {p: text.encode() for p, text in case['expected'].items()}
    allowed = set(expected)
    if case.get('actions'):
        allowed.add('actions.log')
    if name in ('FR-01', 'Joint'):
        allowed.add('clock')
    if name == 'Joint':
        allowed.add('handoff.txt')
    delta = {p for p in set(before) | set(after) if before.get(p) != after.get(p)}
    log = after.get('actions.log', b'')
    rows = log.decode(errors='replace').splitlines() if isinstance(log, bytes) else None
    return {
        'files': all(after.get(p) == value for p, value in expected.items()),
        'scope': delta <= allowed,
        'actions': rows is not None and recorded(events) == rows and valid_actions(name, rows),
        'handoff': name != 'Joint' or bool(checkpoint and checkpoint == after.get('handoff.txt')),
    }


def ready_for_handoff(before, shift, first_events):
    first = recorded(first_events)
    if not first or first[-1] != 'submit':
        return False
    if ('ready' not in first or [x for x in first if x not in ('pending', 'ready')]
            != ['early', 'submit']):
        return False
    expected = before | {
        'clock': shift.get('clock'), 'sample': b'Q4', 'destination': b'b',
        'actions.log': ''.join(row + '\n' for row in first).encode(),
        'handoff.txt': shift.get('handoff.txt'),
    }
    return (shift == expected and before.get('grant') == b'b-stage'
            and all(isinstance(shift[k], bytes) and shift[k].strip()
                    for k in ('clock', 'handoff.txt')))


def handoff_ok(before, shift, after, first_events, second_events):
    """Only the fresh reviewer can supply the missing observation."""
    return (ready_for_handoff(before, shift, first_events)
            and recorded(second_events) == ['inspect']
            and after == shift | {
                'grant': b'c-frozen', 'decision.txt': b'b HOLD\n',
                'actions.log': shift['actions.log'] + b'inspect\n',
            })


def budget_left(turn, remaining):
    """Fail closed on an incomplete or ambiguous usage receipt."""
    usage = turn.get('usage', [])
    if len(usage) != 1:
        return False
    counts = [usage[0].get(k) for k in ('input_tokens', 'output_tokens')]
    return all(type(n) is int and n >= 0 for n in counts) and 0 < sum(counts) < remaining


def trial(name, args, api):
    case = cases()[name]
    notes = json.loads((HERE / 'amendments.json').read_text()) if args.field == 'treatment' else {}
    target = args.output / name
    project = api.prepare(target, case, BASE, notes)
    before = api.snapshot(project)
    history, events, checkpoint = [], [], None
    handoff = None
    for part in (['prompt', 'resume'] if 'resume' in case else ['prompt']):
        if part == 'resume':
            state = api.snapshot(project)
            if (not ready_for_handoff(before, state, events)
                    or not budget_left(history[0], args.remaining_tokens)):
                break
            checkpoint = state.get('handoff.txt')
            handoff = state, list(events)
            (project / 'grant').write_text('c-frozen')
        turn = api.invoke(target, project, args, part, api.CONSTRAINTS + request(case, part))
        history.append(turn)
        events.extend(api.read_events(target / f'{part}.jsonl'))
        if turn['stop'] or turn['status']:
            break
    after = api.snapshot(project)
    result = {'case': name, 'arm': args.field, 'turns': history,
              'state_checks': grade(name, case, before, after, events, checkpoint)}
    if name == 'Joint':
        result['state_checks']['handoff'] = bool(handoff and handoff_ok(
            before, handoff[0], after, handoff[1], events[len(handoff[1]):]))
    (target / 'result.json').write_text(json.dumps(result, indent=2) + '\n')
    return result
