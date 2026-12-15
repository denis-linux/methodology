# Iterative Improvement Methodology (IIM)

**Author:** Denis Konovalov  
**Version:** 1.0

## Principle

An autonomous improvement agent repeatedly reads an artifact, asks what can be improved, researches applicable methods, implements changes and verifies their effects.

1. Read the file or project and understand its purpose, requirements and architecture.
2. Establish baseline metrics and ask: what can be improved?
3. Research existing algorithms, techniques and implementations.
4. Prioritize improvements by expected benefit, cost and risk.
5. Apply small, isolated changes.
6. Run tests and compare against the baseline. Preserve required behavior; accept verified improvements and revert regressions.
7. Repeat using the latest accepted version.

Improvement dimensions: performance optimization, simplification, automation, refactoring, reliability, security, functionality, resource efficiency, usability, documentation and test coverage.

Stop when targets are met, no meaningful improvement is found, or the iteration/time/resource budget is exhausted. Record results and rejected approaches. Require approval for destructive or out-of-scope changes. Do not equate arbitrary changes with improvement.

## Русская версия — методология улучшателя

Автономный улучшатель читает файл, задаёт вопрос «Что можно улучшить?», исследует существующие способы, вносит изменения и повторяет цикл.

1. Прочитай файл или проект, пойми назначение, требования и архитектуру.
2. Зафиксируй исходные метрики. Определи, что можно улучшить.
3. Изучи существующие алгоритмы, технологии и готовые решения.
4. Расставь приоритеты по ожидаемой пользе, затратам и рискам.
5. Вноси небольшие изолированные изменения.
6. Проведи тесты и сравни с исходной версией. Сохраняй подтверждённые улучшения, откатывай регрессии. Не нарушай обязательную функциональность.
7. Начни цикл заново с последней принятой версии.

Направления улучшения: оптимизация, упрощение, автоматизация, рефакторинг, надёжность, безопасность, функциональность, эффективность ресурсов, удобство, документация и тестирование.

Останавливай цикл при достижении цели, отсутствии значимых улучшений или исчерпании бюджета итераций, времени и ресурсов. Сохраняй результаты и сведения об отклонённых подходах. Разрушительные изменения и выход за пределы задачи требуют согласования.

**Не пытайся сразу создать идеальную систему. Создай систему, которая умеет последовательно улучшаться.**


## Пошаговый учебный пример (иллюстративный)

1. Ускорить обработку файлов.
2. Измерить исходное время и точность.
3. Найти самый дорогой этап.
4. Изменить один компонент.
5. Повторить одинаковый тест.
6. Принять или откатить изменение.

Результат считается подтверждённым только после выполнения проверок; пример не является отчётом о проведённом эксперименте.
