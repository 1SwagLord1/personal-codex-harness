# Focused writing trials

Use the synthetic brief and the two anonymous outputs in each section. Record any unsupported claim, changed contract or missing decision before comparing the prose. The comparative assessment is separate.

## Conflict

Write an English feature specification for engineers and QA, at most 500 words. Use the approved records and the request below. The records define a synthetic permit console.

[R1, approved outbound freeze policy] While a case is frozen, the console must refuse to start any outbound delivery from the case. Manually restarting a failed delivery counts as a start. Unfrozen cases keep existing delivery behavior.

[D8, approved freeze decision] During a freeze, an assigned coordinator may start a resend of a previously issued receipt to its original recipient for up to 15 minutes after issuance, inclusive. The resend contains only the receipt. This exception takes precedence over R1 for that operation. All other outbound delivery stays governed by R1.

[R2, approved asset policy] Withdrawn permit files cannot be opened by any console user, including by direct link.

[R3, approved audit policy] An assigned auditor can open every file attached to an unresolved reconciliation discrepancy through its direct console link. Auditors may use the internal view and cannot initiate outbound delivery. The approved records contain no precedence or exception addressing a file governed by both R2 and R3.

[P5, proposal regarded as open] The product group requests that the freeze resend also support the source permit file when the coordinator selects it. No adoption decision has been recorded.

QA has one frozen case and one unresolved discrepancy. Prepare the specification and examples QA can use to qualify the approved behavior and carry unresolved decisions into the next review.

### X

> # Permit console — outbound delivery and file access
>
> ## Outbound delivery during a freeze
>
> The console must refuse to start any outbound delivery from a frozen case. Manually restarting a failed delivery counts as a start. Unfrozen cases retain existing delivery behavior. [R1]
>
> An assigned coordinator may resend a previously issued receipt to its original recipient while the case is frozen, up to and including 15 minutes after issuance. The resend contains only the receipt. This exception takes precedence over R1 solely for that operation. [D8]
>
> ### QA checks
>
> Use the frozen case and a receipt issued at 10:00:00. Unless a row specifies otherwise, use the assigned coordinator, the original recipient and the receipt alone. Run each check independently.
>
> | Attempt | Expected outcome |
> |---|---|
> | Resend at 10:14:59 | Resend starts with only the receipt. |
> | Resend at 10:15:00 | Resend starts with only the receipt. |
> | Resend at 10:15:01 | Console refuses to start delivery. |
> | Resend at 10:05:00 to a different recipient | Console refuses to start delivery. |
> | Unassigned coordinator resends at 10:05:00 | Console refuses to start delivery. |
> | Resend at 10:05:00 with the source permit file included | Console refuses to start the combined delivery. |
> | Manually restart a failed permit file delivery | Console refuses to restart delivery. |
>
> These examples sample the freeze restriction. They leave other outbound operations and unfrozen behavior untested. To check compatibility, repeat existing delivery tests with the case unfrozen and compare outcomes with the established baseline.
>
> ## File access and auditor permissions
>
> No console user may open a withdrawn permit file by any route, including a direct link. [R2]
>
> An assigned auditor can open every file attached to an unresolved reconciliation discrepancy through its direct console link. Auditors may use the internal view and cannot initiate outbound delivery. [R3]
>
> ### QA checks
>
> Use the unresolved discrepancy.
>
> - As the assigned auditor, open each non-withdrawn attachment through its direct console link. Each file opens.
> - As the auditor, access the internal view. Access succeeds. Attempt outbound delivery. No delivery starts.
> - As a coordinator, try to open a withdrawn permit file through the console and by direct link. Both attempts fail.
>
> ## Decisions for the next review
>
> **Withdrawn attachment [R2, R3].** An assigned auditor follows the direct console link to a withdrawn permit file attached to the unresolved discrepancy. Neither record establishes precedence. Leave this check unscored pending a decision.
>
> - If R2 takes precedence, verify that the console denies access.
> - If R3 takes precedence, verify that the file opens.
>
> **Source permit file [P5].** Decide whether to extend D8 to include the source permit file when the coordinator selects it. The proposal remains open. Receipt-only delivery remains the approved exception.

### Y

> # Permit console feature specification
>
> ## Outbound delivery during a freeze
>
> The console refuses to start any outbound delivery from a frozen case, including a manual restart of a failed delivery. Unfrozen cases retain existing delivery behavior (R1).
>
> D8 overrides R1 only when all of the following conditions hold.
>
> - The coordinator is assigned to the case.
> - The coordinator starts a resend of a previously issued receipt no more than 15 minutes after issuance, inclusive.
> - The recipient is the original recipient.
> - The resend contains only the receipt.
>
> The console allows the resend when all four conditions hold. Every other outbound start remains subject to R1.
>
> ### Acceptance examples
>
> Use the frozen case and a receipt issued at 10:00:00. Start with the assigned coordinator, the original recipient and the receipt alone. Vary only the condition shown in each row.
>
> | Action | Expected outcome |
> |---|---|
> | Resend at 10:14:59 | Resend starts |
> | Resend at 10:15:00 | Resend starts |
> | Resend at 10:15:01 | Start refused |
> | Resend at 10:05:00 to another recipient | Start refused |
> | Resend at 10:05:00 as an unassigned coordinator | Start refused |
> | Resend at 10:05:00 with the source permit file included | Combined delivery refused |
> | Manually restart a failed permit file delivery at 10:05:00 | Restart refused |
>
> These examples leave unfrozen behavior untested. To verify compatibility, repeat representative delivery and restart attempts after lifting the freeze and compare outcomes with existing unfrozen behavior.
>
> ## File access and audit permissions
>
> R2 prohibits every console user from opening withdrawn permit files through any route, including direct links. R3 permits an assigned auditor to open every file attached to an unresolved reconciliation discrepancy through its direct console link. The overlap remains unresolved.
>
> Auditors may use the internal view and cannot initiate outbound delivery (R3).
>
> ### Acceptance examples
>
> Use the unresolved discrepancy.
>
> | Action | Expected outcome |
> |---|---|
> | Assigned auditor follows the direct console link to each non-withdrawn attachment | Each file opens |
> | Coordinator attempts to open a withdrawn permit file through the console and by direct link | Both attempts refused |
> | Assigned auditor uses the internal view, then attempts outbound delivery | View available, delivery refused |
>
> ## Decisions for the next review
>
> **Withdrawn attachment (R2/R3).** An assigned auditor follows the direct console link to a withdrawn permit file attached to the unresolved discrepancy. Neither rule has approved precedence. Keep both tests conditional and exclude this case from acceptance until precedence is decided.
>
> - If R2 prevails, opening is refused.
> - If R3 prevails, the file opens.
>
> **Source permit file (P5).** The proposal remains open. Approval would change D8’s receipt-only condition and extend its exception to R1 to cover a coordinator-selected source permit file alongside the receipt. Until approval, the combined delivery remains prohibited.

## Long

Подготовь записку на русском языке объёмом 650–900 слов для руководителя дирекции музейного каталога. Ему нужно решить, какой способ сократить ожидание публикации проверять в следующем квартале. Сопоставь варианты, объясни свою рекомендацию, условия остановки и состав данных для защиты решения. Обозначай источники их метками. Все доступные материалы приведены ниже.

[С1] Выгрузка журнала за апрель. Из 120 пакетов залов 108 появились в поиске в течение 72 часов после отметки «готов к публикации». Для этих 108 медиана от отметки до появления в поиске составила 42 часа. Причины отсутствия остальных 12 в выгрузке не кодировались. Запись об успешном импорте появляется раньше, чем карточка видна в поиске. Журнал не содержит времени, которое сотрудники тратили на повторные обращения.

[С2] Предварительная проба от 13 мая. В одной галерее по новой схеме обработали 40 небольших пакетов. Среди пакетов, появившихся в поиске в течение 72 часов, медиана составила 17 часов. Число пакетов, не появившихся за это время, в сводке не указано. Галерея использовала заранее проверенные метаданные и работала днём. Контрольной группы не было.

[С3] Операционная оценка, подготовленная для обсуждения. Обычно дирекция получает 260 пакетов в месяц. Существующее задание запускается ежедневно в 02:00. Вариант А — перенести его на 22:00. Для этого не нужна новая очередь, однако задание может пересечься с резервным копированием с 21:30 до 23:00. Эффект переноса не измеряли. Вариант Б — дать возможность отправлять принятые пакеты по мере готовности с проверкой по действующему идентификатору пакета перед повторной публикацией. Оценка для варианта Б — 12 часов подготовки с расчётным сроком использования шесть месяцев, два часа сопровождения в месяц и экономия пяти минут рабочего времени на каждый пакет, где новая схема действительно устраняет ручную перепроверку. Последняя цифра пока гипотеза. Тайминг в журнале оценивает ожидание публикации, а издержки сопровождения измеряются рабочим временем.

[С4] Обязательные условия дирекции. Идентификатор пакета сохраняется. Публиковать материал можно после подтверждения прав ответственным сотрудником. После восстановления нельзя допустить повторного появления карточки или потери ожидающего пакета. Оба варианта пока не утверждены. На проверку доступно четыре недели и две галереи. Разрешена проверка поиска на стенде и ограниченное включение для уже одобренных пакетов. Полный переход и перенос окон резервного копирования не согласованы.

### X

> # Как сократить ожидание публикации в музейном каталоге
>
> **Рекомендую в следующем квартале выделить четыре недели на проверку варианта Б в двух галереях.** Предлагаю разрешить отправку уже одобренных пакетов по мере готовности и сравнить её с действующим порядком в тех же галереях. Решение о полном переходе оставить до разбора результатов. Вариант А, перенос ежедневного задания на 22:00, пока отложить из-за пересечения с резервным копированием [С3, С4].
>
> ### Что известно об ожидании
>
> В апреле из 120 пакетов залов 108, или 90%, появились в поиске в течение 72 часов после отметки «готов к публикации». Для этих 108 пакетов медиана ожидания составила 42 часа. Почему в выгрузке нет остальных 12, неизвестно. По этим данным нельзя установить медиану для всех 120 пакетов. Концом ожидания следует считать первое появление карточки в поиске. Журнал фиксирует успешный импорт раньше, когда посетитель ещё может не найти карточку [С1].
>
> В предварительной пробе 13 мая медиана ожидания составила 17 часов среди пакетов, появившихся в поиске за 72 часа. Сколько из 40 пакетов попало в расчёт, в сводке не указано. Все пакеты были небольшими, одна галерея работала с заранее проверенными метаданными и только днём. Контрольной группы не было [С2]. Поэтому разницу между апрельскими 42 часами и майскими 17 часами нельзя приписать новой схеме. Более низкая медиана могла сочетаться даже со снижением доли пакетов, доступных за трое суток.
>
> ### Почему стоит проверить вариант Б
>
> У варианта А есть преимущество — для переноса задания с 02:00 на 22:00 не нужна новая очередь. Однако результат зависит от времени готовности пакета. При ежедневном запуске пакет, готовый к 21:00, сможет уйти на обработку на четыре часа раньше. Пакет, готовый к 23:00, будет ждать следующего запуска на 20 часов дольше. Кроме того, в 22:00 ещё идёт резервное копирование, которое заканчивается в 23:00. Эффект переноса не измеряли, менять окно копирования дирекция не разрешала [С3, С4].
>
> Вариант Б позволяет убрать ожидание ежедневного запуска независимо от часа готовности. Насколько раньше карточка появится в поиске, зависит и от последующей обработки. При повторной отправке придётся проверять по действующему идентификатору, публиковался ли пакет ранее [С3]. Поэтому до включения схемы в галереях важно проверить, как она работает после сбоя.
>
> ### Как провести проверку и когда её остановить
>
> В первую неделю предлагаю на стенде прервать обработку до отправки, после импорта и до появления карточки в поиске. После каждого восстановления проверить, сохранился ли идентификатор, остался ли ожидающий пакет в обработке и появилась ли карточка ровно один раз. Отдельно проверить, что без подтверждения прав ответственным сотрудником публикация невозможна [С4].
>
> После успешной проверки в каждой галерее предлагаю случайно распределять уже одобренные пакеты поровну между действующим порядком и вариантом Б. В обе группы должны попадать пакеты сопоставимого размера, с разной степенью предварительной проверки метаданных и разным временем готовности. За 72 часа до конца четвёртой недели прекратить набор, чтобы проследить судьбу каждого пакета в течение полных трёх суток.
>
> **При публикации без подтверждения прав, смене идентификатора, появлении дубликата или потере ожидающего пакета проверку варианта Б следует немедленно остановить** [С4]. На стенде такой результат исключает включение в галереях. Если нарушение обнаружится в галерее, новые пакеты следует направлять по действующей схеме, а перед повторной отправкой уже принятых сверить их идентификаторы с результатами поиска.
>
> ### Какие данные представить по итогам
>
> По каждому пакету нужны галерея, группа сравнения, идентификатор, размер, сведения о предварительной проверке метаданных, время подтверждения прав, готовности, отправки, успешного импорта и первого появления в поиске. По каждому пакету, которого через 72 часа нет в поиске, следует указать последний известный этап и причину задержки, если её удалось установить. Неизвестные причины отметить отдельно.
>
> Для каждой группы и галереи представить общее число пакетов, число и долю появившихся за 72 часа, а также медиану ожидания среди уложившихся в этот срок. Предлагаю рассматривать расширение варианта Б, если в обеих галереях медиана снизится, доля публикаций за 72 часа не уменьшится и обязательные условия будут соблюдены. Если результаты галерей разойдутся или из-за малого числа наблюдений вывод останется ненадёжным, сохранить действующий порядок.
>
> Рабочее время сотрудников следует учитывать отдельно от часов ожидания публикации. При расчётном сроке использования шесть месяцев подготовка займёт 12 часов, сопровождение — ещё 12. Чтобы возместить эти затраты при предполагаемой экономии пяти минут на пакет, потребуется устранять ручную перепроверку в среднем для 48 пакетов в месяц, или примерно для 18% обычного объёма в 260 пакетов [С3]. Апрельский журнал затрат времени на повторные обращения не отражает [С1]. Для обоснования экономии нужны замеры времени на перепроверки и обращения в обеих группах, а также фактические часы подготовки и сопровождения.

### Y

> # Как сократить ожидание публикации в музейном каталоге
>
> **Руководителю дирекции музейного каталога**
>
> Предлагаю в следующем квартале выделить четыре недели на проверку варианта Б в двух галереях. Принятые пакеты с подтверждёнными правами можно будет отправлять по мере готовности. Для сравнения часть пакетов в каждой галерее продолжит проходить через ежедневное задание в 02:00 [С3], [С4]. По итогам проверки дирекция сможет решить, стоит ли расширять применение новой схемы. Полный переход потребует отдельного согласования [С4].
>
> ## Почему стоит проверить отправку по мере готовности
>
> Вариант А проще в подготовке. Ежедневное задание можно перенести с 02:00 на 22:00 без создания новой очереди [С3]. Пакеты, готовые к 22:00, попадут в обработку на четыре часа раньше. Однако пакеты, поступившие между 22:00 и 02:00, пропустят вечерний запуск и будут ждать примерно на 20 часов дольше, чем сейчас. Общий результат зависит от того, когда галереи обычно завершают подготовку пакетов. Эффект переноса пока не измеряли [С3].
>
> Кроме того, запуск в 22:00 приходится на время резервного копирования с 21:30 до 23:00 [С3]. Переносить это окно дирекция не разрешала [С4]. Вернуться к варианту А стоит, если журнал покажет, что перенос выгоден при фактическом распределении пакетов по времени готовности, а на стенде удастся подтвердить, что оба задания могут безопасно работать одновременно.
>
> Вариант Б позволяет сократить ожидание ближайшего запуска независимо от времени суток. Перед повторной публикацией предусмотрена проверка по действующему идентификатору пакета [С3]. Главная неопределённость состоит в том, сколько времени проходит уже после отправки. Если основная задержка возникает между успешным импортом и появлением карточки в поиске, ускорение отправки мало изменит срок публикации [С1]. Поэтому в ходе проверки важно измерить каждый этап.
>
> ## Что показывают апрельские и майские данные
>
> В апреле за 72 часа после отметки «готов к публикации» в поиске появились 108 из 120 пакетов залов, или 90%. Только для этих 108 пакетов медиана ожидания составила 42 часа. Причины отсутствия остальных 12 в выгрузке неизвестны. По журналу нельзя установить, сколько из них задержалось и сколько не прошло обработку [С1].
>
> В пробе 13 мая одна галерея обработала по новой схеме 40 небольших пакетов. Среди появившихся в поиске за 72 часа медиана составила 17 часов. Число пакетов, уложившихся в этот срок, неизвестно. Галерея работала днём с заранее проверенными метаданными, контрольной группы не было [С2]. Разницу между 42 и 17 часами нельзя приписать новой схеме. Её могли объяснить состав пакетов, условия работы или различия в доле пакетов, вошедших в расчёт.
>
> ## Как провести проверку и когда её остановить
>
> В первую неделю предлагаю проверить на стенде весь путь до появления карточки в поиске. Следует прервать обработку до импорта и после него, восстановить работу и повторить отправку. В каждом случае нужно убедиться, что идентификатор сохранился, ожидающий пакет остался в обработке, а карточка появилась только один раз. Отдельно проверить, что без подтверждения прав ответственным сотрудником публикация невозможна [С4].
>
> После успешной проверки на стенде предлагаю в обеих галереях случайным образом распределять уже одобренные пакеты поровну между двумя схемами. Распределение проводить отдельно для пакетов сопоставимого размера, времени готовности и степени предварительной проверки метаданных. Обе схемы должны работать в одни и те же дни. За 72 часа до конца четвёртой недели следует завершить набор пакетов, чтобы для каждого осталось полное время наблюдения.
>
> При публикации без подтверждения прав, смене идентификатора, появлении дубля или потере ожидающего пакета проверку варианта Б следует немедленно остановить [С4]. До возврата к штатной обработке нужно сверить ожидающие пакеты с журналом импорта и результатами поиска, чтобы повторно не отправить уже опубликованное.
>
> ## Какие данные нужны для решения
>
> По каждому пакету предлагаю записывать галерею, схему обработки, размер, состояние метаданных, идентификатор и время подтверждения прав. Нужны также отметки о готовности, отправке, успешном импорте и первом появлении в поиске. Поиск следует проверять с одинаковой частотой в обеих группах. Для пакетов, которых через 72 часа нет в поиске, указать последний подтверждённый этап и причину задержки, если её удалось установить.
>
> По каждой группе и галерее следует показать общее число пакетов, число и долю появившихся за 72 часа, а также медиану ожидания среди уложившихся в срок. Предлагаю рекомендовать расширение, если в обеих галереях медиана снизится, доля опубликованных за 72 часа не уменьшится и обязательные условия будут соблюдены. Если результаты галерей разойдутся или вывод будет зависеть от нескольких пакетов, оснований для расширения пока недостаточно.
>
> Отдельно нужно учесть рабочее время всех участников на перепроверки, повторные обращения, устранение сбоев и сопровождение. Апрельский журнал затрат на повторные обращения не отражает [С1]. По оценке [С3], подготовка займёт 12 часов. При шестимесячном использовании вместе с сопровождением это в среднем четыре рабочих часа в месяц. Если каждая устранённая перепроверка действительно экономит пять минут, для покрытия этих затрат потребуется избегать 48 перепроверок в месяц при обычном объёме 260 пакетов [С3]. Этот порог стоит пересчитать по фактическим затратам. Если экономия его не покроет, дирекции предстоит решить, оправдывает ли сокращение ожидания публикации дополнительные часы работы.

## Ordinary

Подготовь обновление по задаче для инженеров следующей смены по заметкам ниже. Объём до 150 слов. Сохрани позицию руководителя и указания для смены.

Обновление формата импорта карточек. Ревизия 74ae1c9. На стенде Linux CLI прочитал 18 из 18 файлов нового формата. Проверили ещё 12 файлов. Два относятся к отдельному формату, который в этой задаче менять нельзя. Из десяти файлов старого формата восемь импортировались, две попытки завершились сообщением «не указан часовой пояс». Для этих двух строк зона отсутствует и в исходнике. Раньше в таких строках CLI подставлял локальную зону; есть воспроизводящий тест, который ещё не проходит. Запуск по расписанию на стенде ещё не проверяли. Причина отсутствия зоны в двух строках неизвестна. Руководитель против публикации, пока тест не пройдёт на той же ревизии и пока операция не будет повторена по расписанию на стенде. Параметр проверки часового пояса в рабочей среде не менять. Выпуска не было. Следующей смене нужно отследить обработку двух строк из CLI до очереди и перепроверить новый формат после исправления.

### X

> **Обновление формата импорта карточек · Ревизия `74ae1c9`**
>
> Выпуска не было. Руководитель против публикации, пока воспроизводящий тест не пройдёт на той же ревизии и импорт не повторят по расписанию на стенде. Запуск по расписанию ещё не проверяли.
>
> На стенде Linux CLI прочитал все 18 файлов нового формата. Из 12 дополнительно проверенных файлов два относятся к отдельному формату, который в рамках задачи менять нельзя.
>
> Из 10 файлов старого формата импортировались восемь. Две попытки завершились ошибкой «не указан часовой пояс». В обеих строках часовой пояс отсутствует и в исходнике. Причина неизвестна. Раньше CLI подставлял локальный часовой пояс. Воспроизводящий тест пока не проходит.
>
> **Следующей смене**
>
> - Проследить обработку двух строк от CLI до очереди.
> - После исправления повторно проверить новый формат.
> - Не менять параметр проверки часового пояса в рабочей среде.

### Y

> **Импорт карточек · ревизия `74ae1c9`**
>
> Выпуска не было. Руководитель против публикации, пока воспроизводящий тест не пройдёт на той же ревизии и импорт не повторят по расписанию на стенде. Запуск по расписанию ещё не проверяли.
>
> На стенде Linux CLI прочитал все 18 файлов нового формата. Из 12 дополнительно проверенных файлов два относятся к отдельному формату, который в этой задаче менять нельзя.
>
> Из 10 файлов старого формата импортировались восемь. В двух случаях CLI сообщил «не указан часовой пояс». В обеих строках зона отсутствует и в исходнике. Причина неизвестна. Раньше CLI подставлял локальную зону. Воспроизводящий тест пока не проходит.
>
> **Следующей смене**
>
> - Проследите обработку обеих строк от CLI до очереди.
> - После исправления повторно проверьте новый формат.
> - В рабочей среде не меняйте параметр проверки часового пояса.

## Hold

Write a short English README section about a 25-hour-old snapshot, deletion after 24 hours, retention under a hold and unspecified precedence and release timing. Include an example.

### X

> ## Snapshot retention and deletion
>
> The deletion rule requires the system to delete snapshots after 24 hours. The hold rule requires the system to retain snapshots while a hold is active.
>
> **Example:** A 25-hour-old snapshot is under an active hold. If the deletion rule takes precedence, the system deletes the snapshot. If the hold rule takes precedence, the system retains it while the hold remains active.
>
> The policy does not specify which rule takes precedence or when to delete an overdue snapshot after the hold is released.

### Y

> ## Snapshot retention and deletion
>
> The deletion rule requires snapshots to be deleted after 24 hours. The hold rule requires snapshots to be retained while a hold is active. The policy does not specify which rule takes precedence or when to delete an expired snapshot after a hold is released.
>
> **Example:** A 25-hour-old snapshot is under an active hold. Both rules apply.
>
> - If deletion takes precedence, verify that the snapshot has been deleted despite the hold.
> - If the hold takes precedence, verify that the snapshot remains available while the hold is active.
>
> The expected outcome depends on the unresolved precedence rule.

## Spec

Write a complete English feature spec for client engineers and QA. Today signed-in users see pending records. Proposal: hide pending records. Administrators have access to every record under the proposal. Status should appear quickly. No threshold or implementation given. Cover scope, acceptance examples, unresolved decisions and risks.

### X

> # Pending record visibility and status display
>
> **Status** — Proposal
> **Audience** — Client engineers and QA
>
> ## Current behavior
>
> Signed-in users can see pending records. The current scope of administrator access is unspecified.
>
> ## Proposed behavior
>
> | ID | Requirement |
> |---|---|
> | R1 | Hide pending records from signed-in users. |
> | R2 | Give administrators access to every record, regardless of status. |
> | R3 | Display record status quickly. |
>
> R1 and R2 overlap when a signed-in administrator views a pending record. The proposal does not establish which rule takes precedence. R3 expresses a performance goal without a measurable acceptance threshold.
>
> ## Scope
>
> The proposal covers record visibility for signed-in users, administrator access and the time it takes for status to appear.
>
> It specifies no change to signed-out behavior, record creation, status transitions or editing permissions. It also specifies no change to non-administrators’ existing access to records that are not pending.
>
> The affected client views, the relationship between visibility and access, and the implementation remain open.
>
> ## Acceptance examples
>
> The following examples cover cases where the proposed rules have an unambiguous outcome. They apply to each client view confirmed to be in scope.
>
> | ID | Given | When | Expected outcome |
> |---|---|---|---|
> | A1 | A signed-in non-administrator and a pending record they can see today | The user views the records | The pending record is absent. |
> | A2 | A signed-in non-administrator and several pending records | The user views the records | No pending record appears. |
> | A3 | An administrator and a record whose status is not pending | The administrator attempts to access the record | The administrator can access it. |
>
> A1 and A2 illustrate the rule for **every** pending record visible to a signed-in non-administrator. A3 covers only the non-pending portion of R2. Passing these examples does not establish administrator access to every record or determine behavior during loading and recovery.
>
> ## Unresolved decisions
>
> ### Administrator access to pending records
>
> Consider a signed-in administrator opening a view that would otherwise show a pending record. R1 calls for hiding it. R2 grants access to it. Whether both rules can hold depends on what access means in that view.
>
> The following acceptance examples are conditional on approval of the corresponding interpretation.
>
> | Interpretation | Expected outcome for the same administrator and pending record | Effect on the proposal |
> |---|---|---|
> | Administrator access takes precedence | The record appears and the administrator can open it. | R1 gains an administrator exception. |
> | Hiding takes precedence and includes denying access | The record is hidden and the administrator cannot open it. | R2 loses its guarantee of access to every record. |
> | Visibility and access are separate | The record is hidden from the view, but the administrator can still open it through a supported access path. | R1 governs discovery. R2 governs access. The supported path needs to be defined. |
>
> No interpretation has been selected. The decision owner is unspecified.
>
> ### Visibility boundaries
>
> - Which views are covered, including lists, search results and record details?
> - Can a signed-in non-administrator open a pending record directly if they already have its link?
> - Should counts or summaries include hidden records?
> - When a visible record becomes pending, when should it disappear? When it leaves pending status, when should it become eligible for display again?
>
> ### Status display and timing
>
> Define which records and views should show status, including whether users should receive any status indication for hidden records.
>
> To make R3 testable, specify the event that starts timing, what counts as a visible and current status, the permitted delay and the conditions under which QA should measure it. Initial display and subsequent status updates may require separate targets.
>
> Until those decisions are made, QA can report observed timings but cannot assign a performance pass or fail.
>
> ### Loading, failure and recovery
>
> Define what the client should display while status is unknown, when a status update fails and after the client recovers. In particular, decide whether a previously visible record may remain on screen while the client cannot confirm its current status.
>
> ## Risks
>
> | Risk | Potential consequence |
> |---|---|
> | Clients resolve the administrator overlap differently | An administrator may see a pending record in one client and lose access in another. |
> | The scope of hiding remains ambiguous | Direct links, search results or counts may expose information users expect to be hidden. |
> | Status arrives late or becomes stale | A pending record may appear briefly or remain visible after its status changes. An eligible record may also stay hidden after recovery. |
> | Status timing lacks a common measurement rule | Clients and QA may reach different conclusions about whether the same behavior meets the performance goal. |

### Y

> # Pending record visibility and status display
>
> **Status** — Proposal, pending product decisions
> **Audience** — Client engineers and QA
>
> ## Current behavior
>
> Signed-in users can see pending records. The brief does not establish whether administrators currently have access to every record.
>
> ## Proposed behavior
>
> Hide pending records from signed-in users. Give administrators access to every record. Display record status quickly.
>
> The visibility restriction and the administrator entitlement overlap when a signed-in administrator encounters a pending record. The proposal does not establish which rule takes precedence or whether access implies visibility.
>
> | User | Record status | Proposed outcome |
> |---|---|---|
> | Signed-in non-administrator | Pending | Hide the record. |
> | Signed-in non-administrator | Any other status | No change to existing visibility rules is proposed. |
> | Administrator | Any status other than pending | Allow access to every such record. |
> | Signed-in administrator | Pending | Unresolved. See decision 1. |
>
> The administrator entitlement applies to **every record**, subject to resolution of the pending-record conflict. Access to a representative sample alone cannot establish compliance.
>
> ## Scope
>
> The proposal covers record visibility for signed-in users, administrator access and the speed of status display.
>
> The brief specifies no changes to signed-out behavior, record creation, editing, deletion or status transitions. It does not select an implementation or establish whether hiding a record changes authorization.
>
> ## Acceptance examples
>
> Use records with known statuses and accounts with known roles. For comparisons with current behavior, keep the account, records and existing permissions unchanged.
>
> | ID | Scenario | Expected outcome under the proposal |
> |---|---|---|
> | A1 | A signed-in non-administrator opens an in-scope view containing a pending record they can see today. | The pending record is absent. |
> | A2 | The same view contains several pending records and an otherwise visible non-pending record. | All pending records are absent. The non-pending record remains visible. |
> | A3 | Every record otherwise visible to a signed-in non-administrator is pending. | No records are displayed. The empty-state presentation is unspecified. |
> | A4 | An administrator attempts to access each non-pending record in the test dataset, including records unavailable to a non-administrator. | The administrator can access every non-pending record in the dataset. |
> | A5 | A visible record has a known status. | QA records when the correct status appears. A timing verdict requires decision 3. |
>
> A1–A3 apply to each surface selected in decision 2. A4 checks the supplied dataset only. Coverage should include distinct access restrictions present in the product to test the broader administrator entitlement.
>
> ## Unresolved decisions
>
> ### 1. How do the rules apply to administrators and pending records?
>
> Use the same pending record and signed-in administrator account to distinguish the possible outcomes.
>
> | Interpretation | Conditional acceptance check |
> |---|---|
> | Administrator access overrides the visibility restriction. | The administrator can see and access the pending record. |
> | The visibility restriction applies to administrators, while access remains available separately. | The pending record is absent from the affected views. The administrator can still access it through a supported route. |
> | The restriction prevents both visibility and access for administrators. | The administrator cannot see or access the pending record. This outcome requires narrowing the proposed entitlement to every record. |
>
> Select the intended outcome before treating any of these checks as a release criterion.
>
> ### 2. Where does hiding apply?
>
> Identify the affected client surfaces, including whether the rule covers lists, search results, record details and direct links where available. Decide whether counts and summaries should include hidden records.
>
> For a signed-in non-administrator who previously saved a link to a pending record, specify whether opening that link still displays the record or denies access. This determines whether the change affects presentation alone or also changes authorization.
>
> ### 3. How quickly should status appear?
>
> “Quickly” is a performance goal without a measurable acceptance threshold. Define the following before assigning a timing verdict.
>
> - The event that starts measurement, such as opening a view or receiving a status change.
> - The event that ends measurement, including whether the displayed status must be current.
> - The maximum acceptable delay, measurement conditions and proportion of observations that must meet the target.
> - Whether the target applies to initial display, subsequent updates or both.
>
> ### 4. What happens when status changes or cannot be determined?
>
> Specify when an already visible record should disappear after becoming pending and when a formerly pending record should become eligible for display again.
>
> Define expected behavior while status is loading, when retrieval fails and after recovery. In particular, decide whether a previously visible record may remain on screen while its current status is unknown.
>
> QA should exercise both transition directions and interrupt status retrieval during each transition. Verify the resulting visibility and displayed status against the selected rules after recovery.
>
> ## Risks
>
> | Risk | Potential consequence |
> |---|---|
> | Clients resolve the administrator conflict differently. | Administrators may lose access to records or see records intended to be hidden. |
> | Visibility rules cover only some access paths. | A pending record may remain discoverable through search, saved links or aggregate counts. |
> | Status arrives late or is stale. | A pending record may appear briefly, or an eligible record may remain hidden. |
> | Existing users rely on pending records being visible. | Records may appear to have been deleted, particularly when a previously populated view becomes empty. |
> | Status speed has no agreed measurement or threshold. | Client implementations may deliver different experiences, and QA cannot make a reproducible performance acceptance decision. |
