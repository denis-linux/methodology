# Tool-First Methodology (TFM)

**Author:** Denis Konovalov  
**Version:** 1.0

## English

Before asking AI to execute a large task, ask it to design and implement tools that minimize unnecessary inference and repetitive work.

1. Describe the global task, desired outcome and acceptance criteria.
2. Decompose the task into operations.
3. Separate operations requiring reasoning from deterministic or automatable work.
4. Ask AI which tools it could create or reuse to accelerate execution. Evaluate development cost, expected reuse and benefit.
5. Implement and test the tools, preferably using existing libraries and simple algorithms.
6. Execute the task using verified tools, reserving model inference for tasks that need it.
7. Measure end-to-end time, tokens, resources and quality against a direct-execution baseline. Save useful tools for reuse.

Example: for a thousand research papers, automate retrieval, text extraction, deduplication, indexing and filtering; use AI for interpretation and synthesis. Validate filtering to avoid losing relevant evidence.

Avoid building tools when direct execution is cheaper. Respect permissions and test generated code in isolation.

## Русская версия — сначала создай инструменты

Если перед ИИ стоит масштабная задача, сначала опиши её и конечный результат. Затем спроси: какие инструменты ты можешь написать, чтобы максимально ускорить выполнение и не тратить вычисления на работу, которую можно автоматизировать?

1. Опиши глобальную задачу, конечный результат и критерии успеха.
2. Раздели задачу на операции.
3. Отдели интеллектуальные задачи от механических и автоматизируемых.
4. Попроси ИИ предложить инструменты, которые он может создать или переиспользовать. Оцени стоимость разработки и ожидаемую экономию.
5. Напиши и протестируй инструменты, используя готовые библиотеки и простые алгоритмы там, где это возможно.
6. Выполни задачу проверенными инструментами, обращаясь к нейросети там, где действительно требуется интеллект.
7. Сравни полное время выполнения, токены, ресурсы и качество с прямым выполнением. Сохрани полезные инструменты для повторного использования.

Пример: анализ тысячи научных статей. Автоматизируй скачивание, извлечение текста, удаление дубликатов, индексацию и фильтрацию; используй ИИ для анализа и выводов. Проверяй, что фильтрация не исключает важные материалы.

Не создавай инструмент, если прямое выполнение дешевле. Соблюдай ограничения доступа и проверяй сгенерированный код в изолированной среде.

**ИИ должен решать интеллектуальные задачи, а механическую работу делегировать инструментам.**

Combine with RFR, RUR, AEM and IIM. Effectiveness depends on workload and must be measured.


## Пошаговый учебный пример (иллюстративный)

1. Обработать тысячу статей.
2. Разделить скачивание, извлечение и анализ.
3. Использовать программы для первых двух этапов.
4. Проверить извлечение на выборке.
5. Передать ИИ только релевантные фрагменты.
6. Сравнить затраты и качество.

Это сценарий применения, а не отчёт о выполненном эксперименте.
