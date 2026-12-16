# Infinite Recursive Improvement (IRI) — Бесконечное рекурсивное улучшение

**Author:** Denis Konovalov · **Version:** 0.1 · Proposed research methodology

## Принцип
Плато — сигнал диагностировать ограничения текущего способа улучшения, а не доказательство абсолютного оптимума. Система должна сохранять возможность непрерывного возобновления, менять стратегию и улучшать сам улучшатель. Бесконечный рост ограниченной метрики не гарантируется.

## Родители
[IIM](iterative-improvement-methodology.md), [UIC](universal-improvement-cycle.md), [RAC](recursive-algorithm-creation.md), [RASI](recursive-ai-self-improvement.md), [DAIR](dual-agent-iterative-refinement.md), [MCIM](multi-criteria-improvement-methodology.md).

## Семь уровней
1. Параметры.
2. Операции: удаление, перестановка, объединение.
3. Алгоритмы.
4. Архитектура.
5. Методология исследования.
6. Улучшатель.
7. Механизм эволюции и распределения ресурсов.

## Цикл
Зафиксировать цель, обязательные требования, независимые тесты и исходную версию. Выбрать ветвь из архива, профилировать, искать готовые методы и формировать кандидатов. Тестировать корректность, эффективность, затраты и регрессии. Сохранять лучшие проверенные решения и перспективные альтернативные ветви; применять Парето-отбор при нескольких критериях. Не подменять улучшение формальным изменением метрики. При плато диагностировать шум измерения, недостаток бюджета, ограниченность операторов или фундаментальный предел. Изменить стратегию либо уровень, улучшить сам оптимизатор, проверить новую архитектуру. При исчерпании бюджета сохранить checkpoint, приостановить ветвь, переключиться на другую и вернуться при появлении нового опыта.

## Операторы выхода из плато
Изменение параметров, удаление операций, перестановка, объединение, замена компонентов, математическая альтернатива, возврат к предыдущему поколению, скрещивание, перенос из другой области, новые научные публикации, изменение представления задачи, архитектурная замена, пересмотр предположений, улучшение оптимизатора, улучшение измерений без ослабления независимых тестов, альтернативный алгоритм с нуля, исследование теоретического предела, отложенное возвращение.

## Архитектура
Координатор, Алгоритматор, Улучшатель, Метаулучшатель, Исследователь, Критик, Экспериментатор, Бенчмаркер, Селектор, Мутатор, Архивариус, Диагност плато, Планировщик, независимый Контроллер. Сохранять версии, происхождение, измерения, отвергнутые попытки и причинные связи. Контроллер защищает требования, тесты и разрешения, ограничивает бюджет и обеспечивает восстановление.

```mermaid
flowchart TD
 A[Выбор ветви] --> B[Генерация кандидатов]
 B --> C[Независимые тесты]
 C --> D{Значимый прогресс?}
 D -->|Да| E[Архив и отбор]
 D -->|Нет| F[Диагностика плато]
 F --> G[Смена метода или уровня]
 G --> H[Улучшение улучшателя]
 H --> A
 E --> A
 F -->|Бюджет исчерпан| I[Checkpoint и пауза ветви]
 I --> A
```

## Научные механизмы
Kaizen, PDCA/PDSA, Lean, DMAIC, Theory of Constraints, TRIZ, OODA, Double-Loop Learning, Design of Experiments; hill climbing, gradient descent, simulated annealing, tabu search, iterated local search, variable neighborhood search, Bayesian optimization, multi-start, genetic algorithms/programming, differential evolution, memetic algorithms, NSGA-II, novelty search, MAP-Elites, hyperheuristics.

Related work: [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954), [AlphaEvolve](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/), [STOP](https://arxiv.org/abs/2310.02304), [AutoML-Zero](https://proceedings.mlr.press/v119/real20a.html), [POET](https://arxiv.org/abs/1901.01753), [MAP-Elites](https://arxiv.org/abs/1504.04909), [FunSearch](https://github.com/google-deepmind/funsearch), [No Free Lunch](https://research.ibm.com/publications/no-free-lunch-theorems-for-optimization). Related mechanisms, not evidence that the combined methodology is proven.

## Метрики
Прирост за итерацию, стоимость и время до улучшения, доля успешных экспериментов, доля преодолённых плато, перенос на новые задачи, разнообразие, регрессии, эффективность самого улучшателя. Сравнивать с фиксированным оптимизатором при одинаковом бюджете. Остановка по команде, лимитам и ограничениям обязательна; непрерывность реализуется внешним контроллером, а не бесконтрольным циклом.

## English
Preserve an evolutionary archive rather than only the current winner. Detect plateaus, investigate their causes, change search operators or architecture, and improve the optimizer itself. Benchmark independently, retain Pareto-efficient variants, checkpoint and suspend exhausted branches. Resume when new methods or resources are available. Open-ended search is possible, but unbounded improvement is not guaranteed. Compare the proposed architecture with a fixed optimizer at equal budgets.


## Пошаговый учебный пример (иллюстративный)

1. Оптимизация достигла плато.
2. Сохранить лучший результат.
3. Проверить параметры и профиль.
4. Если узкое место осталось, изменить алгоритм.
5. Если исчерпан подход, исследовать архитектуру.
6. Остановить цикл при бюджете и сохранить checkpoint.

Это сценарий применения, а не отчёт о выполненном эксперименте.

## Контроль сложности самого улучшателя
При повторном добавлении пересекающихся правил сравнивать три варианта: добавление, объединение без потери семантики и отсутствие изменений. Проверять редкие исключения, независимые регрессии, стоимость интерпретации и сопровождения. При насыщении извлечения опыта переходить к проверке нерешённых гипотез, а не считать повторный анализ независимым свидетельством. [Обоснование и тест](https://github.com/denis-linux/research/blob/main/studies/cross-domain-discovery-and-evidence/recursive-audit-delta.md). Кандидат, эффективность не измерена.
