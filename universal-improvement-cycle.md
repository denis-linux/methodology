# Universal Improvement Cycle (UIC)

**Author:** Denis Konovalov  
**Version:** 1.1

A combined workflow for engineers and autonomous improvement agents, based on the other methodologies in this repository.

## English

1. **Understand and preserve (GFM, RFR):** read the project, define required behavior, success metrics and budget; save a recoverable baseline and run initial tests.
2. **Clean first (CFM):** inventory dependencies, remove verified redundant or irrelevant elements in small steps; retest and revert regressions.
3. **Decompose and measure (BDO):** map architecture, data flows and bottlenecks; profile representative workloads.
4. **Identify improvements (IIM):** review performance, resource usage, simplicity, reliability, security, functionality, usability, documentation and tests; prioritize measurable benefits.
5. **Find existing solutions (RUR, PRL):** search code, papers and dissertations; reconstruct the reasoning behind relevant solutions and check licenses and constraints.
6. **Explore alternatives (CDO, RAM, TRM, HOM):** transfer mechanisms from mature technologies or real-world analogies; consider alternative uses of existing components and historical resource-constrained software.
7. **Research when necessary (NFR):** if a meaningful unresolved problem remains, search prior work and formulate a testable hypothesis; do not require novelty for routine engineering.
8. **Plan in a sandbox (LSM):** compare alternatives, risks and costs; use an isolated test environment and plan a few steps ahead.
9. **Implement (AFR, AEM):** adapt existing solutions or make small independent changes; revisit existing work after three or four concrete development steps when building from scratch.
10. **Validate (RFR, BDO, IIM):** compare against the original and latest accepted baselines under equivalent conditions; run correctness, regression and relevant security tests.
11. **Accept or revert (PFD, IIM):** keep verified improvements only; revert regressions, record failed attempts and reassess the path after repeated failures.
12. **Automate (AEM):** automate verified repeatable operations; test automation itself.
13. **Repeat (IIM):** restart from the latest accepted version, including cleanup. Stop when targets are met, no meaningful improvements remain or the budget is exhausted.

Require approval for destructive or out-of-scope changes. Preserve required behavior and do not weaken tests to manufacture improvements. Record baseline, change, evidence, decision and next step for every iteration.

## Русская версия — универсальный цикл улучшения

1. **Понять и сохранить (GFM, RFR):** прочитай проект, определи назначение, обязательную функциональность, метрики и бюджет; сохрани исходную версию и проведи исходные тесты.
2. **Начать с чистки (CFM):** проверь зависимости, удали подтверждённо лишнее небольшими шагами; проверь работоспособность и откати регрессии.
3. **Разобрать и измерить (BDO):** выдели блоки архитектуры, потоки данных и узкие места; проведи профилирование.
4. **Найти улучшения (IIM):** оцени скорость, ресурсы, простоту, надёжность, безопасность, функциональность, удобство, документацию и тесты; расставь приоритеты.
5. **Найти готовое (RUR, PRL):** ищи код, статьи и диссертации; восстанови причины выбора решений, проверь лицензии и ограничения.
6. **Найти альтернативы (CDO, RAM, TRM, HOM):** изучи механизмы других технологий и аналогии реального мира, альтернативные применения компонентов и методы оптимизации старых программ.
7. **Исследовать при необходимости (NFR):** если осталась значимая нерешённая проблема, проверь литературу и сформулируй проверяемую гипотезу. Для обычной инженерной оптимизации научная новизна необязательна.
8. **Спланировать в тестовом контуре (LSM):** сравни варианты, риски и затраты, используй изолированную среду и продумай несколько шагов.
9. **Реализовать (AFR, AEM):** адаптируй готовое или вноси небольшие независимые изменения. При самостоятельной разработке после трёх-четырёх практических шагов повтори поиск готовых решений.
10. **Проверить (RFR, BDO, IIM):** сравни с исходной и последней принятой версиями в одинаковых условиях; проведи тесты корректности, регрессий и безопасности по необходимости.
11. **Сохранить или откатить (PFD, IIM):** принимай подтверждённые улучшения, откатывай ухудшения, фиксируй неудачи и пересматривай путь при повторных провалах.
12. **Автоматизировать (AEM):** автоматизируй проверенные повторяющиеся операции и протестируй автоматизацию.
13. **Повторить (IIM):** начни заново с последней принятой версии, включая чистку. Остановись при достижении цели, отсутствии значимых улучшений или исчерпании бюджета.

Разрушительные изменения и выход за пределы задачи требуют согласования. Не нарушай обязательную функциональность и не ослабляй тесты ради формального улучшения. Для каждой итерации сохраняй исходные метрики, изменения, доказательства, решение и следующий шаг.

**Очистить → проанализировать → найти готовое → адаптировать → улучшить → проверить → автоматизировать → повторить.**

This workflow is a proposed synthesis, not an experimentally validated universal algorithm. / Это предлагаемое объединение методологий, а не экспериментально подтверждённый универсальный алгоритм.
