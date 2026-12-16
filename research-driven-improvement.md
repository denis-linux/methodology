# Research-Driven Improvement (RDI)

**Author:** Denis Konovalov
**Version:** 1.0

## English
Hypothesis: an autonomous improver can develop projects, ideas and goals by matching concrete improvement needs to existing research. Start with a working baseline. Analyst enumerates and prioritizes improvement targets. Researcher searches GitHub, dissertations, papers and researchers for each target, prioritizing usable implementations. Engineer extracts the practical advantage, filters incompatible solutions, checks licenses and dependencies, and proposes: applying X to component Y may improve metric Z because of mechanism M. Record evidence, expected trade-offs and uncertainty. Prototype, benchmark, accept or reject, repeat. No new model training is required for a first implementation. Compare with unaided improvement at equal budgets.
## Русский
Гипотеза: улучшатор может развивать проекты, идеи и цели через поиск уже существующих решений. 1. Создай работающую исходную версию. 2. Распиши конкретные направления улучшения и метрики. 3. По каждому пункту ищи готовые реализации на GitHub, диссертации, статьи и работы исследователей. 4. Выдели практический смысл и механизм преимущества. 5. Отфильтруй неприменимое, проверь лицензии и зависимости. 6. Сформулируй гипотезу: если применить X к компоненту Y, то метрика Z может улучшиться благодаря механизму M. Укажи доказательства, риски и неопределённость. 7. Адаптируй, измерь, прими или отклони. 8. Повтори. Роли: аналитик, исследователь, инженер. Например, для нейропроцессора ищи маршрутизацию, кэширование, компактные структуры, накопление опыта и семантический поиск. Начальная реализация возможна на существующей LLM с инструментами поиска. Отличие от RUR и IIM — поиск по каждому заранее определённому направлению улучшения.

Proposed methodology; effectiveness requires validation. / Предлагаемая методология; эффективность требует проверки.


## Пошаговый учебный пример (иллюстративный)

1. Ускорить OCR.
2. Измерить время распознавания и загрузки.
3. Найти исследования и готовые движки для узкого места.
4. Проверить совместимость и лицензии.
5. Сравнить на одинаковой выборке.
6. Принять только полезное изменение.

Это сценарий применения, а не отчёт о выполненном эксперименте.

## Фундаментальное правило RFO/1 — 17.12.2026
**НЕТ СМЫСЛА НИЧЕГО ДЕЛАТЬ С НУЛЯ. БЕРИ ГОТОВОЕ И ОПТИМИЗИРУЙ ПОД СВОИ НУЖДЫ, ПАРАМЕТРЫ И ЖЕЛЕЗО.**
Применяй [CBA v0.2 / RFO](constraint-based-adaptation.md): сначала поиск готового решения и готовой оптимизации, затем настройка, замена или композиция, проверка причинного эффекта на целевом железе. Новая реализация — только для обоснованного пробела после ограниченного поиска. Сохраняй качество, права, лицензии и откат. Гипотеза эффективности требует измерений.
