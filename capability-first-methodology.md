# Capability-First Methodology (CAP) / Максимальное использование существующих возможностей
Author / Автор: Denis Konovalov
Version: 1.0

## Principle / Принцип
Before increasing intelligence or buying resources, discover how much the existing system can accomplish with better context, architecture, examples, instructions and tools. / Прежде чем увеличивать интеллект или ресурсы, выясни, сколько уже имеющаяся система способна выполнить при правильной организации контекста, архитектуры, примеров, инструкций и инструментов.

## Algorithm / Алгоритм
1. Define the outcome and acceptance criteria. / Определи результат и критерии приёмки.
2. Inventory existing model, hardware, software, permissions and tools; test a direct baseline. / Изучи возможности модели, оборудования, программ, прав и инструментов; измерь исходный результат.
3. Create a minimal representative foundation: architecture, file structure, examples, instructions, tests and constraints. / Создай минимальную репрезентативную основу: архитектуру, структуру файлов, примеры, инструкции, тесты и ограничения.
4. Delegate continuation using EDC 80/20. Let the model infer patterns, create files and perform authorized actions. / Передай продолжение по EDC 80/20: выявление закономерностей, создание файлов и разрешённые действия.
5. Diagnose failures: missing context, ambiguous instructions, missing tools, limited permissions, context window, reasoning or compute limitations. / Диагностируй ошибки: недостаток контекста, неоднозначность инструкций, отсутствие инструментов, ограничения прав, окна контекста, рассуждений или вычислений.
6. Remove only the measured bottleneck: retrieve relevant files, split tasks, add examples, reuse deterministic tools, or delegate difficult reasoning. Upgrade the model only if justified. / Устрани только измеренное ограничение: поиск нужных файлов, декомпозиция, примеры, готовые детерминированные инструменты или делегирование сложных рассуждений. Меняй модель только при обоснованной необходимости.
7. Verify results against tests, save successful procedures, repeat within budget. / Проверь результаты тестами, сохрани успешные процедуры, повторяй в рамках бюджета.

## Human instruction / Инструкция человеку
Describe the goal and create a small working foundation. Give the existing model access to relevant data and explicitly authorized tools. Ask it to continue independently, report blockers and request only essential input. Review consequential changes. / Опиши цель и создай небольшую рабочую основу. Предоставь имеющейся модели нужные данные и явно разрешённые инструменты. Поручи самостоятельное продолжение, отчёт об ограничениях и запрос только необходимой информации. Проверяй существенные изменения.

## AI instruction / Инструкция ИИ
Read available files and report coverage. Infer the architecture and conventions from evidence. Plan and execute the next bounded steps using existing tools; preserve originals and verify outputs. If blocked, identify the smallest missing capability and propose or implement it within permissions. Do not claim actions you cannot execute. Save checkpoints and ask for help only when necessary. / Прочитай доступные файлы и сообщи охват. Восстанови архитектуру и правила по данным. Планируй и выполняй следующие ограниченные шаги готовыми инструментами; сохраняй оригиналы и проверяй результаты. При блокировке найди минимальную недостающую возможность и предложи или реализуй её в рамках полномочий. Не утверждай, что выполнил недоступное действие. Сохраняй контрольные точки и запрашивай помощь только при необходимости.

## Example / Пример
The methodology repository contains a human-guided corpus. A model proposed 63 methodology candidates and 15 project concepts and published them as separate files. This demonstrates corpus continuation with GitHub tools, not proof that a local model can reproduce it or solve every task. For a local model, test reading a small repository, generating one new file, checking duplicates and running tests through authorized local tools before expanding. / Репозиторий методологий содержит базу, сформированную человеком совместно с ИИ. Модель предложила 63 методологии и 15 проектов и опубликовала их отдельными файлами. Это пример продолжения базы с инструментами GitHub, не доказательство способности локальной модели повторить результат или решить любую задачу. Для локальной модели сначала проверь чтение небольшого репозитория, создание одного файла, проверку дублей и запуск тестов через разрешённые локальные инструменты.

## Related methods / Связи
[EDC 80/20](experience-driven-continuation.md) transfers and extends experience; CAP discovers and unlocks existing capabilities. [SDA](seed-driven-automation.md), [TFM](tool-first-methodology.md), [AMM](absolute-minimum-methodology.md), [PFD](path-first-diagnosis.md), [RFD](research-first-development.md), [NCO](neural-computation-offloading.md) support execution. / EDC продолжает опыт, CAP раскрывает имеющиеся возможности; остальные методы помогают исполнению.

## Validation / Проверка
Compare the same local model A: direct prompt, B: architecture and examples, C: B plus retrieval and tools, D: stronger model baseline. Measure accepted tasks, correctness, human minutes including review, latency, memory, tokens and cost. 80/20 is a target, not a guarantee; some tasks require additional expertise, permissions or resources. No benchmark performed yet. / Сравни одну локальную модель: A — прямой запрос, B — архитектура и примеры, C — B плюс поиск и инструменты, D — более сильная модель как эталон. Измеряй принятые задачи, корректность, минуты человека с проверкой, задержку, память, токены и стоимость. 80/20 — цель, не гарантия; некоторые задачи требуют дополнительных знаний, прав или ресурсов. Бенчмарк пока не проведён.

## Ready prompt / Готовый промпт
Use what is already available. Read the architecture and examples, identify the next useful step, execute it with authorized tools, verify results and report the smallest actual blocker. / Используй то, что уже есть. Прочитай архитектуру и примеры, определи следующий полезный шаг, выполни его разрешёнными инструментами, проверь результат и сообщи минимальное реальное ограничение.


## Worked example / Пошаговый учебный пример

**Local model and Linux tools — illustrative experiment / иллюстративный эксперимент с локальной моделью**

1. Goal: local model reports available RAM accurately. / Цель: локальная модель правильно сообщает доступную RAM.
2. Ask without tools; model cannot know live RAM from weights. / Спрашиваем без инструментов: модель не знает текущую RAM из весов.
3. Question: is intelligence missing or access to data? / Чего не хватает: интеллекта или доступа к данным?
4. Provide architecture and one example instruction: read /proc/meminfo, use MemAvailable, convert units. / Передаём архитектуру и пример инструкции: прочитать /proc/meminfo, использовать MemAvailable, преобразовать единицы.
5. Give authorized read-only tool; model calls it and interprets output. / Даём разрешённый инструмент чтения; модель вызывает его и интерпретирует вывод.
6. Check against direct command; if parsing fails, use deterministic parser instead of larger model. / Сверяем с прямой командой; при ошибке разбора используем детерминированный парсер вместо большей модели.
7. Save working instruction, ask model to extend pattern to disk and uptime, test separately. / Сохраняем рабочую инструкцию, просим продолжить на диск и uptime, тестируем отдельно.
8. Measure human effort and success before claiming benefit. / Измеряем труд человека и успешность до заявления об улучшении.

Teaching rule / Правило обучения: preserve the question, evidence, decision and reason for each transition; distinguish actual observations from hypothetical steps. / Сохраняй вопрос, доказательство, решение и причину каждого перехода; отличай фактические наблюдения от гипотетических шагов.


## Расширение: обнаружение потенциала без заданной цели
[OFU](object-first-utilization-methodology.md) дополняет CAP картой неиспользуемых возможностей, поиском готовых усилителей, альтернативными применениями и сравнением полной полезности. Не считать наличие функции доказательством эффекта.
