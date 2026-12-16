# Reuse-First Research (RUR)

**Author:** Denis Konovalov  
**Version:** 1.0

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
