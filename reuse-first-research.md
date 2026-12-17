# Reuse-First Research (RUR)

## AI execution rule — search before creation

**СНАЧАЛА ИЩИ ГОТОВОЕ. ТОЛЬКО ПОТОМ СОЗДАВАЙ.**

Обязательное правило рабочего процесса ИИ для исследовательских, архитектурных и программных задач: не начинать создание новой реализации, пока не проверены существующие результаты по целевым параметрам.

1. Определи конечный результат и критерии приёмки.
2. Найди готовое в доступной памяти, собственных репозиториях, библиотеках, GitHub, научных статьях, диссертациях и других релевантных источниках. Ищи также по функции, синонимам и аналогам из других областей.
3. Проверь соответствие параметрам, работоспособность, доказательства, ограничения, лицензии и стоимость интеграции.
4. Если готовое подходит — используй. Если подходит частично — адаптируй. Если существует готовая архитектура — начни с неё.
5. Создавай только подтверждённо недостающую часть после ограниченного по бюджету поиска. Повторяй правило рекурсивно для каждой подзадачи.
6. Проверь итог, сохрани источники, версии, изменения и результаты. Не называй отсутствие найденного аналога доказательством новизны.

Порядок: готовый результат → готовая архитектура → готовые компоненты → адаптация → минимальная собственная реализация. Для простых известных задач достаточно проверить доступный готовый навык; не превращай поиск в лишнюю работу. Если поиск недоступен, явно укажи это и не утверждай, что аналога нет. Исключения: явно запрошенная оригинальная реализация или учебная задача, ограничения доступа, лицензий, безопасности и непропорциональная стоимость переиспользования.

EN: Search for a ready-made result before creating anything. Reuse, adapt, compose, then implement only the justified gap. Apply recursively within budget and verify the outcome.


**Author:** Denis Konovalov  
**Version:** 1.1

A practical lesson distilled from a year of engineering and research experience.

## Principle

Even when the chosen path is technically correct, ask whether the work itself is necessary. Someone may already have solved the problem.

1. Define the required outcome.
2. Search GitHub for existing implementations.
3. Review scientific papers, doctoral dissertations and related research.
4. Evaluate existing solutions against requirements, including correctness, licensing and resource constraints.
5. Reuse or adapt suitable solutions. Develop from scratch only when a meaningful gap remains.

For research, an existing implementation can serve as a baseline rather than a reason to abandon the research question. Finding nothing in a search does not establish scientific novelty.

## Русская версия — сначала найди готовое

Если путь выбран правильно, задай следующий вопрос: а действительно ли необходимо делать эту работу самостоятельно?

Прежде чем писать собственное решение, проверь GitHub, научные статьи, диссертации и другие исследовательские работы. Возможно, задача уже решена, а готовый код можно использовать или адаптировать.

Если существующие решения не удовлетворяют требованиям, определи конкретный недостаток и работай над ним, вместо того чтобы повторять всю уже проделанную работу.

**Не создавай заново то, что уже работает. Исследуй то, чего действительно не хватает.**


## Пошаговый учебный пример (иллюстративный)

1. Нужно извлечь текст из PDF.
2. Определить наличие текстового слоя и требования.
3. Найти готовые PDF-библиотеки и OCR.
4. Проверить на трёх типах документов.
5. Переиспользовать подходящий инструмент вместо собственного парсера.

Результат считается подтверждённым только после выполнения проверок; пример не является отчётом о проведённом эксперименте.

## Фундаментальное правило RFO/1 — 17.12.2026
**НЕТ СМЫСЛА НИЧЕГО ДЕЛАТЬ С НУЛЯ. БЕРИ ГОТОВОЕ И ОПТИМИЗИРУЙ ПОД СВОИ НУЖДЫ, ПАРАМЕТРЫ И ЖЕЛЕЗО.**
Применяй [CBA v0.2 / RFO](constraint-based-adaptation.md): сначала поиск готового решения и готовой оптимизации, затем настройка, замена или композиция, проверка причинного эффекта на целевом железе. Новая реализация — только для обоснованного пробела после ограниченного поиска. Сохраняй качество, права, лицензии и откат. Гипотеза эффективности требует измерений.

## v1.1 — Independent rediscovery mechanism / Механика повторного изобретения (2026-12-17)

**DO NOT START FROM SCRATCH. SEARCH FOR THE COMPLETED OUTCOME BEFORE RECONSTRUCTING THE PATH.**

The author's reported experience: after independently designing approximately 80% of a technology's architecture, an AI-assisted search revealed an already completed solution. This is a personal observation, not an independently verified equivalence or a universal law. Similar constraints and goals can lead independent researchers toward similar solutions; a technically correct development path may still be redundant.

Before implementation or experiments, ask AI to search for the final outcome, functional equivalents, implementations, papers, dissertations, patents and negative results across countries, languages and disciplines. Trace backward to foundational work and forward through citations, follow-up studies and repositories to the current frontier. Verify primary sources, functional fit, evidence, reproducibility, licensing and attribution. Reuse complete results where appropriate; adapt partial results; investigate only the verified remaining gap. Apply recursively to each subproblem. Bound search by expected value and repeat when new ideas emerge. Replication, learning and independent validation may justify repeating existing work. No search result alone establishes novelty.

**НЕ ДЕЛАЙ ГЛУПОСТИ. НЕ НАЧИНАЙ С НУЛЯ. СНАЧАЛА НАЙДИ ГОТОВЫЙ КОНЕЧНЫЙ РЕЗУЛЬТАТ.**

Механика: одинаковые цели и ограничения могут приводить независимых исследователей к сходным решениям. Даже правильный путь может оказаться лишним, если его уже прошли другие. Автор описал личный эпизод: самостоятельно разработал архитектуру примерно на 80%, а затем ИИ нашёл готовое завершённое решение. Это наблюдение, не доказанный универсальный закон.

Алгоритм:
1. Определи конечный результат и критерии соответствия, а не план разработки с нуля.
2. Попроси ИИ найти готовый результат и функциональные аналоги, включая другие термины и языки. Ищи по всем доступным странам и дисциплинам: статьи, диссертации, патенты, репозитории, обзоры, отрицательные результаты.
3. Восстанови историю идеи: ранние работы → развитие → последующие исследования и цитирования → современный рубеж. Проверь первоисточники, качество доказательств, код и воспроизводимость.
4. Если готовый результат подходит, используй его с соблюдением лицензий и авторства. Если подходит частично — адаптируй. Если нет — сформулируй конкретный оставшийся пробел.
5. Повтори этот алгоритм для каждой подзадачи и каждой новой идеи. Ограничивай поиск по затратам и ожидаемой пользе.
6. Самостоятельно исследуй только обоснованный пробел; проверяй результат экспериментально. Повторение оправдано для обучения, репликации и независимой проверки.

Метрики: время поиска, часы избегнутой разработки (оценка относительно заранее заданного базового плана), соответствие готового решения требованиям, доля переиспользованных компонентов, остаточный пробел. Отсутствие найденных аналогов не доказывает научную новизну.

Связанные подходы: [Result-First Research](result-first-research.md), [Existing Answer Methodology](existing-answer-methodology.md).


## Personal workflow gate — 17.12.2026 / Перехват генерации
Наблюдение автора: при появлении цели он склонен сразу проектировать решение; поиск субъективно труднее, хотя адаптация готового удаётся хорошо. Гипотеза: проблема не в отсутствии правил, а в отсутствии обязательного шлюза до проектирования. Не считать это диагнозом или универсальной чертой аутизма.
**ПЕРЕД СОЗДАНИЕМ — НАЙДИ, ЗАПУСТИ И ПРОВЕРЬ ГОТОВОЕ.** Передай ИИ минимальное зерно цели, ограничения и критерий успеха. ИИ сначала проверяет собственные репозитории и внешние аналоги, предлагает готовый baseline, оценивает совместимость и только затем выделяет измеренный пробел. Если подходящее решение существует, не создавать новую архитектуру. Если поиск не дал результата в пределах бюджета, фиксировать охват и неизвестное, а не объявлять новизну. Для обучения разрешено воспроизведение пути по PRL. Для доставки результата — минимизировать человеческое время. Проверять долю задач с поиском до проектирования, время до рабочего baseline, часы человека, долю повторно использованных компонентов и число подтверждённых улучшений. Статус: кандидат, не проверено.
EN: Introduce a mandatory pre-design retrieval gate. Delegate internal/external search, run the simplest suitable baseline, and authorize new design only for a measured gap. Distinguish learning from delivery. Evaluate actual human time and accepted outcomes.


## Experience-first retrieval — 17.12.2026
**ПЕРЕД РЕШЕНИЕМ НОВОЙ ЗАДАЧИ ПРОВЕРЬ НАШ СОБСТВЕННЫЙ ОПЫТ И МЕТОДОЛОГИИ.** Сначала прочитай README/индекс, выбери релевантные документы по цели и механизму, прочитай их целиком в нужном объёме. Сообщи автору: «У нас уже есть опыт по этой задаче», дай ссылку и объясни перенос. Затем ищи внешние аналоги, готовые инструменты, параметры и способы оптимизации. Например, для ускорения LLM через предложения фраз сначала проверить готовые speculative decoding, n-gram/prompt lookup, multi-token prediction; LLM генерируют токены, не обязательно буквы. Сравнить качество, задержку, throughput, acceptance rate, память и общий бюджет на целевом железе. Не утверждать результат без измерения. Если репозиторий недоступен, сообщить это, не имитировать чтение. EN: Retrieve relevant internal experience first, cite and apply it, then search external alternatives. Do not claim access or measured results without evidence.
