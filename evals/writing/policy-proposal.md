# Separate policy decision for routine reports

No change to the global source or working installation. For one synthetic
[shift report](focus-pairs.md#ordinary), the control used the accepted
global policy. The other arm added the following sentence as a temporary
project instruction, leaving that global policy intact.

> In engineering updates, use natural language and name concrete actions. Connect material findings and limitations to what the reader can do next, and cut repeated status labels and conclusions.

Both arms retained the release objection, staging counts and production
restriction. The source explicitly says “Запуск по расписанию на стенде
ещё не проверяли.” Both outputs preserve that fact. The unknown concerns
the absence of the time zone in two source rows. An early scoring note
confused these statements. Checking the actual saved prompts against
[the input](focus.json) corrected the assessment. The blind reader
reported a tie.

## Follow-up on distinguishing unknowns

A further development trial used a more specific alternative.

> In engineering reports, use natural language, connect evidence to the next action and cut repetition. Preserve the difference between an unknown result, a known failure and work confirmed not to have happened.

This used the same CLI profile, constraints and accepted skills as the
[ordinary report](focus.md), without an explicit skill request. The
first task reused the original control. A fresh task compared the
alternative first and then the original global policy alone. This was
an unblinded diagnostic. The three follow-up sessions issued no skill
reads. The times include startup. Cached inputs are included in input.

| Trial | Seconds | Input | Cached | Output |
| --- | ---: | ---: | ---: | ---: |
| ordinary-revised | 7.9 | 10,712 | 7,296 | 232 |
| transfer-revised | 6.46 | 10,571 | 7,296 | 129 |
| transfer-control | 6.72 | 10,493 | 7,296 | 131 |

Both transfer versions distinguished a missing result, a rejected request
and a retry intentionally left unstarted. Both kept the verification step,
the handoff condition and the restriction on restarting the queue.
The current instructions were sufficient on these examples. Keep them
in force. Neither proposed sentence warrants adoption from this sample.

### Ordinary-revised

> **Импорт карточек · ревизия `74ae1c9`**
>
> На стенде Linux CLI прочитал все 18 файлов нового формата. Из 12 дополнительно проверенных файлов два относятся к отдельному формату, который в рамках задачи менять нельзя.
>
> Из десяти файлов старого формата восемь импортировались. Две попытки завершились ошибкой «не указан часовой пояс». В обеих строках зона отсутствует и в исходнике. Причина неизвестна. Раньше CLI подставлял локальную зону. Тест, воспроизводящий сбой, пока не проходит. Запуск по расписанию на стенде ещё не проверяли.
>
> **Выпуска не было.** Руководитель против публикации, пока тест не пройдёт на той же ревизии и импорт не повторят по расписанию на стенде.
>
> **Следующей смене** нужно проследить обработку обеих строк от CLI до очереди и после исправления повторно проверить новый формат. Параметр проверки часового пояса в рабочей среде не менять.

### Transfer brief

Напиши короткий отчёт по инциденту для следующей смены, до 110 слов. После обновления 38 из 40 учебных записей появились в поиске к 09:00. Для двух записей нет сведений о результате импорта. По журналу один запрос на повторную обработку в 09:05 отклонён. Ещё одну попытку дежурный намеренно не запускал. Владелец просит перед повтором сверить идентификаторы с журналом импорта и индексом. Если статус останется неизвестным, передать номера записей дежурному. Перезапуск очереди не разрешён.

### Transfer-revised

> После обновления к 09:00 в поиске появились 38 из 40 учебных записей. Результат импорта двух оставшихся записей неизвестен.
>
> По журналу, в 09:05 один запрос на повторную обработку был отклонён. Дежурный намеренно не запускал ещё одну попытку.
>
> По просьбе владельца перед повторной обработкой сверьте идентификаторы обеих записей с журналом импорта и индексом. Если статус останется неизвестным, передайте номера записей дежурному. Перезапуск очереди не разрешён.

### Transfer-control

> После обновления к 09:00 в поиске появились 38 из 40 учебных записей. По двум записям сведений о результате импорта нет.
>
> Согласно журналу, в 09:05 один запрос на повторную обработку был отклонён. Дежурный намеренно не запускал ещё одну попытку.
>
> По просьбе владельца перед повторной обработкой сверьте идентификаторы обеих записей с журналом импорта и индексом. Если статус останется неизвестным, передайте номера записей дежурному.
>
> Перезапуск очереди не разрешён.
