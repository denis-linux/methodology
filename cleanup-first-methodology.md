# Cleanup-First Methodology (CFM)

**Author:** Denis Konovalov  
**Version:** 1.0

## Principle

Before developing, improving or optimizing a system, identify and remove what is unnecessary or unrelated to its purpose. Do not spend resources improving components that should not exist.

1. Define the goal and required functionality.
2. Inventory components, files, functions and dependencies.
3. Identify redundant, obsolete, unused or irrelevant elements.
4. Check dependencies and preserve a recoverable baseline. Remove unnecessary elements in small steps.
5. Verify required behavior and revert regressions.
6. Continue development and optimization only after cleanup.

Applications include unused code, redundant computations, unnecessary services, irrelevant research material and obsolete agent instructions. Do not confuse rarely used but necessary components with unnecessary ones.

## Русская версия — начинай с чистки

Прежде чем разрабатывать, улучшать или оптимизировать систему, проведи уборку. Определи, что лишнее или вообще не относится к делу.

1. Определи цель и обязательную функциональность.
2. Проведи инвентаризацию компонентов, файлов, функций и зависимостей.
3. Найди дублирование, устаревшие, неиспользуемые и не относящиеся к задаче элементы.
4. Проверь зависимости, сохрани исходную версию и удали лишнее небольшими шагами.
5. Проверь работоспособность и откати изменения при регрессии.
6. Только после чистки продолжай разработку, оптимизацию и улучшение.

Применение: программный код, нейронные сети, операционные системы, научные исследования, ИИ-агенты и повседневные задачи. Редко используемый, но необходимый компонент не является лишним.

**Сначала убери лишнее. Затем улучшай оставшееся.**

Лучшая оптимизация ненужного вычисления — его отсутствие.


## Пошаговый учебный пример (иллюстративный)

1. Упростить проект OCR.
2. Сохранить версию и тесты.
3. Составить список зависимостей.
4. Найти неиспользуемый модуль и проверить ссылки.
5. Удалить в отдельной ветке.
6. Запустить тесты и откатить при регрессии.

Результат считается подтверждённым только после выполнения проверок; пример не является отчётом о проведённом эксперименте.
