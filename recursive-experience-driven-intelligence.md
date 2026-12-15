# Recursive Experience-Driven Intelligence (REDI)

**Author:** Denis Konovalov  
**Version:** 1.0  
**Status:** Proposed methodology, requires experimental validation.

## Русская версия

### Главная концепция

Практический интеллект развивается не только благодаря объёму опыта, но и благодаря способности грамотно приобретать, формулировать, записывать, находить, проверять и применять этот опыт. Особое значение имеет умение видеть собственные ошибки, понимать их причины и исправлять механизм, который их порождает.

Не просто проживай опыт — превращай его в доступное для повторного использования знание. Не просто исправляй ошибку — создай способ предотвращения её повторения.

### Алгоритм

1. Определи задачу, критерии успеха и ограничения.
2. Найди релевантный проверенный опыт в памяти.
3. Примени его либо сформулируй новую гипотезу.
4. Выполни задачу и зафиксируй фактический результат.
5. Сравни ожидаемый и наблюдаемый результаты; найди ошибки и недостатки.
6. Исследуй причины, отличая гипотезы от подтверждённых причин.
7. Исправь решение, инструкцию или алгоритм, затем проверь исправление независимыми тестами.
8. Сформулируй опыт ясным языком: что произошло, почему, что делать и при каких условиях.
9. Запиши опыт в структурированную память, добавь ключевые слова, ссылки, версию и статус проверки.
10. Преврати повторяемые действия в инструкции и, когда выгодно, в проверенные инструменты.
11. Проверь перенос принципа на новые задачи; исправляй устаревшие знания.
12. Улучшай сам механизм накопления опыта, поиска, обнаружения и исправления ошибок. Повторяй в пределах разрешений и бюджета; сохраняй возможность возобновления.

### Структура записи опыта

| Поле | Содержание |
|---|---|
| ID, дата, версия | Идентификация и история |
| Задача и контекст | Цель, условия, ограничения |
| Алгоритм | Последовательность действий |
| Ожидание и результат | Планируемый и фактический исход |
| Ошибка | Наблюдаемое отклонение |
| Причина | Подтверждённая причина или маркированная гипотеза |
| Исправление | Изменение решения или процесса |
| Принцип | Обобщаемая закономерность |
| Применимость | Где использовать, где не использовать |
| Доказательство | Тест, измерение, источник |
| Поиск | Ключевые слова, семантическое описание, ссылки |
| Статус | Гипотеза, проверено, устарело, отклонено |

Записывай полезный опыт, а не весь поток информации без разбора. Удаляй дубликаты, связывай похожие записи, сохраняй происхождение и историю исправлений. Не сохраняй секреты и лишние персональные данные.

### Уровни работы с ошибками

0. Не заметить ошибку.
1. Обнаружить ошибку.
2. Исправить последствия.
3. Установить причину.
4. Сохранить причину и проверенное решение.
5. Создать алгоритм предотвращения повторения.
6. Автоматизировать предотвращение.
7. Перенести принцип на другие задачи.
8. Улучшить сам механизм обнаружения и исправления ошибок.

### Архитектура ИИ

| Компонент | Назначение |
|---|---|
| Experience Collector | Собирает полезный опыт |
| Knowledge Formulator | Формулирует проверяемые знания |
| Memory Manager | Индексирует, версионирует и обновляет память |
| Attention Engine | Извлекает релевантный опыт |
| Error Detector | Выявляет отклонения |
| Algorithmator | Исправляет и улучшает инструкции и алгоритмы |
| Meta-Improver | Улучшает сам процесс обучения |

```mermaid
flowchart TD
 A[Задача] --> B[Поиск опыта]
 B --> C[Действие и результат]
 C --> D[Обнаружение ошибок]
 D --> E[Анализ причин и исправление]
 E --> F[Независимая проверка]
 F -->|Не прошло| E
 F -->|Прошло| G[Формулирование и запись опыта]
 G --> H[Индексация и повторное применение]
 H --> A
 H --> I[Улучшение механизма обучения]
 I --> B
```

### Пример: Linux-агент

Агент ошибочно интерпретирует низкий показатель free как нехватку RAM. Он проверяет available, swap и признаки давления на память, уточняет причину ошибки, исправляет диагностическую инструкцию и добавляет тест с большим файловым кешем. При следующем запросе агент находит обновлённую инструкцию и использует её. Это иллюстрация, а не результат проведённого эксперимента.

### Проверка эффективности

Сравни систему с обычным агентом без структурированного накопления опыта на одинаковом бюджете и независимых задачах. Измеряй долю повторных ошибок, качество поиска (precision/recall), время решения, успешность переноса, стоимость ведения памяти, частоту ложных исправлений и регрессий. Сохраняй независимые тесты, возможность отката и контроль разрешений. Не подменяй реальное улучшение ростом числа записей.

## English version

Practical intelligence improves through deliberate acquisition of experience, clear formulation, structured documentation, retrieval, application, error detection and correction. Experience is not merely an event log: it is reusable, contextualized, testable knowledge.

1. Define the task and success criteria.
2. Retrieve relevant validated experience.
3. Apply it or formulate a new hypothesis.
4. Execute and record observed outcomes.
5. Detect discrepancies and errors.
6. Investigate root causes, distinguishing evidence from hypotheses.
7. Correct the underlying mechanism and independently verify the correction.
8. Formulate the lesson clearly and record its context, procedure, outcome, error, cause, correction, transferable principle, applicability, evidence, search tags, version and validation status.
9. Index and reuse knowledge; convert repeatable procedures into tools when justified.
10. Test transfer to new tasks and revise outdated knowledge.
11. Improve the learning, retrieval and error-correction mechanisms themselves.
12. Repeat within authorized resource limits; checkpoint for resumption.

Error maturity: unnoticed error → detection → symptom correction → root-cause analysis → documented correction → preventive algorithm → automation → transfer → improved error detection.

Architecture: Experience Collector, Knowledge Formulator, Memory Manager, Attention Engine, Error Detector, Algorithmator and Meta-Improver.

Evaluate repeated-error rate, retrieval precision/recall, task success, transfer, time, cost and regressions on independent tasks against an equal-budget baseline. More stored information alone is not evidence of greater intelligence. Functional improvement without changing model weights is a testable hypothesis, not a guarantee of general intelligence growth.

## Related methodologies

- [Experience Decoding Methodology](experience-decoding-methodology.md)
- [Recursive AI Self-Improvement](recursive-ai-self-improvement.md)
- [Iterative Improvement Methodology](iterative-improvement-methodology.md)
- [Universal Improvement Cycle](universal-improvement-cycle.md)

**Главный принцип: опыт → формулирование → структурированная память → применение → обнаружение ошибок → исправление → проверка → новый опыт.**
