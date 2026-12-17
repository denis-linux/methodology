# Novelty-First Research (NFR)

**Author:** Denis Konovalov  
**Version:** 1.2

## Principle
Find the frontier of existing knowledge before committing to a solution. Treat novelty as a hypothesis until supported by evidence.

1. Select a narrow research area.
2. Find surveys, systematic maps and doctoral dissertations. Read limitations, discussion, conclusions and future work first, then inspect relevant papers in full.
3. Extract candidate gaps: unresolved questions, limitations, conflicting findings, untested combinations, cross-domain transfers, new conditions, questionable assumptions and replication failures.
4. Search newer papers, patents, dissertations and code; follow references backward and citations forward. Record search terms, databases, dates and inclusion criteria.
5. Rank gaps by significance, evidence of unresolved status, feasibility and testability.
6. Formulate a research question, falsifiable hypothesis and provisional contribution relative to the closest prior work.
7. Run a minimal controlled experiment against relevant baselines; measure accuracy, latency, resources and uncertainty as appropriate.
8. Repeat the literature search, document reproducibility and seek expert review. Revise or reject the novelty claim if contradicted.

AI can automate extraction and screening, but each claim must be checked against the original source. No search proves absolute novelty.

## Русская версия — исследование от научной новизны

1. Выбери узкое направление.
2. Найди обзоры, систематические карты и диссертации. Начни с Limitations, Future Work, Discussion и Conclusion; затем прочитай релевантные работы полностью.
3. Выдели кандидатов: нерешённые вопросы, ограничения, противоречия, комбинации методов, перенос между областями, новые условия, спорные предположения и проблемы воспроизводимости.
4. Проверь, не решена ли задача: свежие статьи, цитирования в обе стороны, патенты, диссертации, GitHub. Фиксируй запросы, базы, даты и критерии отбора.
5. Оцени значимость пробела, доказательства его существования, реализуемость и проверяемость.
6. Сформулируй вопрос, опровержимую гипотезу и предполагаемую новизну относительно ближайших аналогов.
7. Проведи минимальный контролируемый эксперимент, сравни с базовыми методами.
8. Повтори поиск, проверь воспроизводимость и обсуди результат с экспертом. При необходимости пересмотри гипотезу.

ИИ может извлекать ограничения из публикаций, искать последующие работы и ранжировать кандидатов. Проверяй выводы по первоисточникам. Отсутствие найденного аналога не доказывает новизну.

**Сначала найди границу известного. Затем попробуй выйти за неё.**

## Methodological references / Источники
- Petersen et al. (2015), [Guidelines for conducting systematic mapping studies in software engineering: An update](https://doi.org/10.1016/j.infsof.2015.03.007).
- Wohlin (2014), [Guidelines for snowballing in systematic literature studies](https://doi.org/10.1145/2601248.2601268).
- Wohlin et al. (2020), [Guidelines for the search strategy to update systematic literature reviews](https://doi.org/10.1016/j.infsof.2020.106366).

This workflow is a practical synthesis, not an exhaustive systematic review or a guarantee of scientific novelty.

## Evidence-based discovery methods / Методы из первоисточников

- Robinson et al. (2011): classify missing evidence by its nature and cause; derive research questions. [Report](https://www.ncbi.nlm.nih.gov/books/NBK62478/).
- Alvesson and Sandberg (2011): identify assumptions in existing literature and formulate questions that challenge them. [Paper](https://doi.org/10.5465/amr.2009.0188). Their related study examined 52 articles: https://doi.org/10.1177/1350508410372151.
- Swanson and Smalheiser (1996): find complementary literatures, identify intermediate concepts linking A to B and B to C, propose and test an A–C hypothesis. [Primary paper with seven cases](https://cdn.aaai.org/KDD/1996/KDD96-051.pdf).

### Operational synthesis / Практический алгоритм

1. Select a field and collect relevant publications.
2. Extract missing evidence, contradictions and limitations (Robinson).
3. Identify and challenge assumptions (Alvesson and Sandberg).
4. Search for complementary knowledge and intermediate mechanisms across fields (Swanson).
5. Formulate testable hypotheses, search prior art and run controlled experiments.

По методологии PRL восстанови документированный путь исследователей, а не только их итоговые выводы. Выбери область, собери публикации, извлеки пробелы и противоречия, проверь предположения, найди связующие механизмы в других областях, сформулируй гипотезы, проверь аналоги и проведи эксперимент.

This is an adaptation of documented methods to engineering research, not a validated universal discovery algorithm. / Это адаптация методов к инженерным исследованиям, а не экспериментально подтверждённый универсальный алгоритм.

## Frontier Context Continuation / Продолжение научного контекста

After locating the frontier, reconstruct the research as one decision per chat message and continue with real experimental feedback. See the full bilingual algorithm, prompt and benchmark in [RND — FCC](./reverse-novelty-discovery.md#frontier-context-continuation-fcc--продолжение-научного-контекста).

После нахождения границы знаний восстанови исследование в виде чата: одно решение — одно сообщение. Продолжай с нерешённой проблемы, добавляя реальные результаты экспериментов. Полный алгоритм, промпт и бенчмарк — в RND по ссылке выше.


## Пошаговый учебный пример (иллюстративный)

1. Ускорить INT8-инференс.
2. Найти обзоры и ограничения реализаций.
3. Выделить предполагаемый пробел в конкретном операторе.
4. Проверить более новые статьи и код.
5. Сформулировать гипотезу и контрольный эксперимент.
6. Не заявлять новизну до проверки.

Результат считается подтверждённым только после выполнения проверок; пример не является отчётом о проведённом эксперименте.


## Путь 1 — Research Frontier Discovery (RFD-F)

[Пошаговая методология дешёвого поиска точки продолжения исследования](research-frontier-discovery.md). Сначала открытые обзоры и авторефераты, затем ограничения, прямое/обратное цитирование и проверка свежих российских и международных работ. Выход — карточка последнего подтверждённого результата, нерешённого ограничения и доступного продолжения со статусом доказательности. Путь 2 — генерация и проверка гипотез по существующим методам. Новизна не гарантируется.


## IFMS — короткий режим поиска идеи (17.12.2026)
Если конечное намерение — найти идею для кандидатского исследования, не начинай проектирование системы. Используй [IFMS в RFD-F](research-frontier-discovery.md): готовые работы → ограничения → проверка продолжений → минимальный вклад → один приоритетный кандидат с источниками, baseline и тестом. EN: find the research question before designing the technology; use IFMS. Proposed, not validated.
