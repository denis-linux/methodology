# Experience-First Intelligence (EFI) / Интеллект через опыт

**Author / Автор:** Denis Konovalov. v0.1, 2026-12-15. Working hypothesis.

## Principle (EN)
Experience is a primary resource for developing functional intelligence. Information becomes usable experience when the system extracts a mechanism, applies it, receives feedback and validates transfer to another task. Intelligence is not reducible to experience alone; generalization, reasoning and adaptation also matter. External procedural memory may improve system-level performance without changing model weights.

## Cycle
Goal → retrieve previous experience or a working human artifact → remove relevant abstractions (ARM) → reconstruct actions → reproduce and test → extract reusable principle → validate transfer → store versioned experience → retrieve for the next task. Failed attempts become diagnostic evidence, not automatically accepted rules.

## Русская версия
Главная гипотеза: интеллект развивается прежде всего через накопление и использование опыта. Не начинай каждую задачу с нуля. Найди чужой или собственный опыт, раскрой его архитектуру и механизм, пройди путь самостоятельно, проверь результат, извлеки применимое правило и сохрани его. Опыт должен быть доступен при следующей задаче, а не просто лежать в архиве. Различай прочитанный, воспроизведённый и проверенный на переносе опыт. Накопление данных само по себе не доказывает рост интеллекта.

```mermaid
flowchart TD
 A[New task] --> B[Retrieve experience]
 B --> C[Unwrap relevant abstractions]
 C --> D[Reproduce mechanism]
 D --> E[Feedback and verification]
 E --> F[Extract instruction or tool]
 F --> G[Independent transfer test]
 G -->|Pass| H[Versioned experience memory]
 G -->|Fail| C
 H --> B
```

## Memory contract
Store goal, conditions, source, architecture, actions, observations, failures, outcome, tests, applicability, version and verification status. Keep candidate knowledge separate from validated procedures. Retrieve by task similarity and verify preconditions. No secrets or unnecessary personal data. Use bounded improvement loops.

## ChatGPT prompt / Промпт для ИИ
> Перед решением незнакомой задачи найди готовый рабочий аналог и релевантный опыт. Не воспринимай объект как неделимую абстракцию: раскрой архитектуру, взаимодействия, алгоритмы и конкретные операции до уровня, необходимого для цели. Воспроизведи и проверь механизм, отдели факты от гипотез. После решения извлеки проверяемую инструкцию, условия применимости, ошибки и тесты. Если доступно разрешённое хранилище, сохрани полезный опыт для следующих задач. Не повторяй рассуждения, которые можно заменить проверенным инструментом. Проверяй перенос на новых задачах.

## Evaluation
Compare fixed-model systems with no procedural memory, raw logs, and validated reusable experience on held-out tasks over repeated iterations. Measure success, transfer, regressions, retrieval accuracy, tokens, latency and maintenance cost. Improvement in system performance is not proof of increased intrinsic model intelligence. Related: [ARM](abstraction-removal-methodology.md), [PRL](path-reconstruction-learning.md), [EDM](experience-decoding-methodology.md), [RASI](recursive-ai-self-improvement.md).


## Пошаговый учебный пример (иллюстративный)

1. Агент впервые проверяет RAM.
2. Найти документированную команду.
3. Выполнить и сверить результат.
4. Записать условия и инструкцию.
5. Применить принцип к другой машине.
6. Сохранить подтверждённый навык.

Это сценарий применения, а не отчёт о выполненном эксперименте.
