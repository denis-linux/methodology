# Experience-Driven Continuation (EDC 80/20) / Продолжение человеческого опыта
Author / Автор: Denis Konovalov
Version: 1.0

## Principle / Принцип
A human creates a representative seed corpus of individual files; an AI extracts the underlying patterns and continues the work. 20% human and 80% AI is a target for effort allocation, not an empirical law. / Человек создаёт репрезентативную базу отдельных файлов; ИИ извлекает закономерности и продолжает работу. 20/80 — ориентир распределения усилий, не доказанный закон.

## Human instruction / Инструкция человеку
1. Define the goal, scope and quality criteria. / Определи цель, границы и качество.
2. Create diverse examples, one concept per file, including reasons, decisions, failures and constraints. / Создай разнообразные примеры: одна концепция — один файл, с причинами, решениями, ошибками и ограничениями.
3. Provide the corpus and authorize the output location. / Передай базу и укажи разрешённое место сохранения.
4. Ask the model to infer patterns and propose continuations. / Попроси выявить закономерности и продолжить.
5. Review a sample, correct errors and approve useful outputs. / Проверь выборку, исправь ошибки, подтверди полезные результаты.
6. Add verified corrections to the seed corpus; repeat. / Добавь проверенные исправления в базу и повтори.

## AI instruction / Инструкция ИИ
1. Inventory files, read accessible content, report unread files. / Инвентаризируй и прочитай файлы, сообщи о непрочитанных.
2. Extract goals, patterns, causal reasoning, style and constraints with provenance. / Извлеки цели, закономерности, причинные связи, стиль и ограничения со ссылками.
3. Map coverage and gaps; distinguish source facts from inferred patterns. / Построй карту покрытия и пробелов; отдели факты от выводов.
4. Generate candidate continuations, check duplicates and consistency. / Сгенерируй продолжения, проверь дубли и согласованность.
5. Save one concept per file in recommendations/ or another authorized output directory; update index, preserve originals. / Сохрани каждую концепцию отдельным файлом в recommendations/ или другой разрешённой директории, обнови индекс, сохрани оригиналы.
6. Verify file publication and report counts, errors and uncertainty. / Проверь публикацию, сообщи количество, ошибки и неопределённость.
7. Use approved outputs and corrections as trusted examples; keep unapproved suggestions separate. Stop at budget or quality limit. / Используй подтверждённые результаты и исправления как проверенные примеры, отделяй неподтверждённые предложения. Остановись при исчерпании бюджета или снижении качества.

## Example / Пример
The methodology repository supplied human-authored principles and prior collaborative files. The model proposed 63 methodology candidates and 15 projects, published as 78 separate files plus a catalog in recommendations/. The earlier audit was partial; these are proposals, not validated discoveries. / Репозиторий методологий содержал авторские принципы и совместно подготовленные файлы. ИИ предложил 63 методологии и 15 проектов, опубликованных как 78 отдельных файлов и каталог recommendations/. Предыдущий аудит был частичным; предложения не являются проверенными открытиями.

## Distinction / Отличие
[SDA](seed-driven-automation.md) generalizes a demonstrated task into a skill; [Methodology Generator](methodology-generator.md) recursively generates methodologies; [EEA](experience-extraction-and-automation.md) extracts experience. EDC generalizes corpus-based continuation to any suitable collection of intellectual artifacts, with explicit human/AI roles and review boundaries. / SDA обобщает демонстрацию в навык, генератор создаёт методологии, EEA извлекает опыт. EDC описывает продолжение произвольной подходящей базы интеллектуальных материалов с разделением ролей и проверкой.

## Evaluation / Проверка
Compare human-only work with assisted continuation at equal quality. Measure human time including review, accepted outputs, duplicate rate, factual errors and total cost. Vary seed size and diversity; do not assume 20% is sufficient. Context-based continuation is not weight training. / Сравни ручную работу с продолжением ИИ при равном качестве. Измеряй время человека с учётом проверки, принятые результаты, дубли, ошибки и стоимость. Варьируй объём и разнообразие примеров; 20% не обязательно достаточно. Работа с контекстом не является обучением весов.

## Ready prompt / Готовый промпт
Read my files, infer my goals and reasoning from evidence, identify gaps, propose useful continuations, check duplicates, save each separately, preserve originals and report what you actually verified. / Прочитай мои файлы, восстанови цели и логику по данным, найди пробелы, предложи полезные продолжения, проверь дубли, сохрани каждое отдельно, не меняй оригиналы и сообщи, что реально проверено.


## Worked example / Пошаговый учебный пример

**Actual repository example / Реальный пример репозитория**

1. Denis supplied principles and examples; the shared repository accumulated individual methodology files. / Денис передал принципы и примеры; накопились отдельные файлы методологий.
2. Question: what is missing? Assistant read the index and a subset of files; full content audit was not completed at that stage. / Чего не хватает? ИИ прочитал индекс и часть файлов; полный аудит тогда не завершён.
3. Infer categories: research, architecture, experience, development, decisions and methodology management. / Выделяем направления: исследование, архитектура, опыт, разработка, решения и управление методологиями.
4. Propose 63 methods and 15 projects as candidates, not proven discoveries. / Предлагаем 63 метода и 15 проектов как кандидатов.
5. Denis requests one file per idea in recommendations/. / Денис просит отдельный файл на каждую идею в recommendations/.
6. Publish 78 files and a catalog, update main README. / Публикуем 78 файлов и каталог, обновляем README.
7. Later verify each indexed file exists and is nonempty; use feedback to improve next iteration. / Позднее проверяем наличие и непустое содержимое каждого файла; используем обратную связь.
8. Human time was not measured, so 80/20 remains a target. / Время человека не измерялось, 80/20 остаётся целью.

Teaching rule / Правило обучения: preserve the question, evidence, decision and reason for each transition; distinguish actual observations from hypothetical steps. / Сохраняй вопрос, доказательство, решение и причину каждого перехода; отличай фактические наблюдения от гипотетических шагов.
