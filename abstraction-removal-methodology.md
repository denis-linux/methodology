# Abstraction Removal Methodology (ARM) / Методология снятия абстракций

**Author / Автор:** Denis Konovalov. v0.1, 2026-12-15. Engineering hypothesis.

## Principle (EN)
Before attempting an unfamiliar task, find a working implementation and unwrap its abstractions into architecture, interfaces, interactions, state transitions and executable operations. Stop at the level sufficient to understand, reproduce and adapt the mechanism. Abstractions are useful interfaces, not inherently defects; remove opacity selectively, then reconstruct a useful abstraction.

## Algorithm (EN)
1. Specify the target result and acceptance tests.
2. Find an existing working artifact with compatible requirements, version and license.
3. Map its architecture: components, entry points, interfaces, inputs, outputs, dependencies and lifecycle.
4. Trace real execution and data/control flow. For each unclear block ask what it receives, does, changes and returns.
5. Recursively unwrap only blocking abstractions into concrete operations; distinguish observed behavior from inferred intent.
6. Reproduce the smallest working mechanism in an isolated test environment; verify intermediate states, errors and resource cleanup.
7. Modify one requirement and test transfer. Save the verified architecture, algorithm, applicability and failures as reusable experience.
8. Re-abstract into a concise interface or instruction after understanding; avoid unnecessary exploration.

## Русская версия
Перед созданием неизвестного объекта сначала изучи готовый рабочий объект. Сними абстракцию: архитектура → компоненты → интерфейсы → взаимодействия → алгоритм → конкретные действия и состояния. Не изучай всё подряд: раскрывай только те уровни, которые мешают выполнить цель. После понимания верни удобные абстракции.

1. Определи результат и проверку.
2. Найди рабочий аналог, проверь совместимость и лицензию.
3. Нарисуй архитектуру и жизненный цикл.
4. Проследи реальный путь данных и управления, выясни вход, действие, результат каждого блока.
5. Рекурсивно раскрой непонятные механизмы до проверяемых операций.
6. Воспроизведи минимальный рабочий вариант в изолированной среде; проверь промежуточные состояния и ошибки.
7. Измени условие задачи и проверь перенос опыта.
8. Сохрани проверенную схему, инструкцию, ограничения и тесты; снова собери удобную абстракцию.

```mermaid
flowchart TD
 A[Target abstraction] --> B[Working reference]
 B --> C[Architecture and interfaces]
 C --> D[Interactions and state transitions]
 D --> E[Concrete operations]
 E --> F[Reproduce and test]
 F -->|Unclear or failed| D
 F --> G[Transfer to new task]
 G --> H[Verified reusable experience]
 H --> I[Rebuild useful abstraction]
```

## Example: Linux kernel module
Choose a working module matching the intended subsystem and kernel version. Identify registration/init, callbacks, dependencies, state, concurrency and exit/unregister where applicable. Trace one representative request through the module; determine ownership and cleanup on failure. Build a minimal analogue in a disposable VM, verify loading, expected behavior, failure handling and unloading where supported. Adapt one feature and retest. Do not assume all modules have identical architecture or require all these interfaces. This is an illustrative plan, not an executed benchmark.

## Experience-First Intelligence
ARM converts external documented experience into verified procedural experience; see [EFI](experience-first-intelligence.md). Related methods: [PRL](path-reconstruction-learning.md), [AFR-A](architecture-first-reuse.md), [RASI](recursive-ai-self-improvement.md).

## Evaluation
Compare direct implementation, reading-only, and ARM on matched unfamiliar tasks. Measure time to correct result, transfer to a changed requirement, defects, documentation accuracy and cost of exploration. No novelty or universal performance advantage established.


## Bidirectional abstraction ladder / Лестница абстракций и эффекта (17.12.2026)
Вход: объект, контекст, пользовательская цель. Исследуй три оси: декомпозиция реализации (фильм → изображение/звук → сигналы и операции), процесс получения (сценарий → производство → проверка), функциональный эффект (восприятие → эмоции/понимание/эстетика/информация → ценность для конкретной аудитории). Для каждого уровня фиксируй инварианты, альтернативные реализации, причинные гипотезы и измерения. Поднимись от технического средства к эффекту, затем вернись вниз к минимальному способу его получить. Не утверждай, что фильм сводится к одной эмоции или что все люди предпочитают одно и то же; эффект зависит от контекста и аудитории. Контрпример: документальный фильм может быть ценен точностью информации без сильного эмоционального отклика. Проверка: сравнить альтернативы по целевому эффекту, стоимости и сохранению требований. EN: Traverse implementation, production and effect axes; re-implement the desired function at the cheapest sufficient level. Hypothesis.
