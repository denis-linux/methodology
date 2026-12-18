# Result-First Research (RFR)

**Author:** Denis Konovalov  
**Version:** 1.0

> Make it work. Then make it efficient.

## Core principle

Start with the desired final outcome, not with an optimal architecture. Build a working baseline using existing technologies, even if it is computationally expensive. Only then investigate how to achieve equivalent results with fewer resources.

## Step 1 — Realize the final outcome

- Define the desired behavior and measurable acceptance criteria.
- Use existing models, RAG, libraries and tools without prematurely optimizing them.
- Build an end-to-end prototype and verify its behavior.
- Record quality, latency, memory consumption and computational cost as a baseline.

## Step 2 — Optimize the implementation

- Identify redundant computation and bottlenecks.
- Compare retrieval approaches, including vector, hybrid and simple deterministic search.
- Replace large models with smaller specialized models or classical algorithms where possible.
- Reuse verified executable tools instead of repeating inference.
- Compare each modification against the baseline under equivalent conditions. Preserve required functionality and quality.

## Example: Linux Agent

[Linux Agent](https://github.com/denis-linux/linux-agent) illustrates the approach. The intended architecture uses a model to solve unfamiliar tasks, create and test reusable programs, and store tools, instructions and lessons from errors in separate directories. Known tasks can then execute saved tools without model inference.

The project demonstrates direct execution for disk and RAM tasks and generation and reuse of a CPU-temperature conversion function. Universal tool synthesis and routing remain in development. This is learning through executable external memory, not neural-network weight retraining.

## Research question

What is the minimum computational cost required to achieve the verified outcome?

---

## Русская версия

**Result-First Research — исследование от конечного результата.**

### Шаг 1. Реализовать конечную цель

Начинать с конца: определить, что должна делать готовая система, и реализовать это любым доступным способом. Использовать существующие нейросети, RAG, библиотеки и инструменты, даже если первая версия будет тяжёлой и медленной. Проверить результат и зафиксировать исходные метрики.

Например, в Linux Agent нейросеть используется для решения новых задач. Целевая архитектура предусматривает создание и проверку собственных инструментов, сохранение инструкций и уроков из ошибок в отдельных папках. При повторном запросе готовый инструмент может выполняться без нейросети. Это обучение через внешнюю исполняемую память, а не изменение весов модели. Повторное использование отдельных инструментов уже реализовано; универсальное создание инструментов остаётся в разработке.

### Шаг 2. Оптимизировать

После подтверждения работоспособности исследовать более простые способы получения того же результата: оптимизировать или заменить RAG, сравнить векторный и обычный поиск, использовать меньшую модель, заменить нейросетевые вычисления классическими алгоритмами, исключить повторные вычисления.

Каждое изменение проверять относительно исходной версии по качеству, скорости, памяти и вычислительным затратам. Сохранять требуемую функциональность.

**Сначала получить результат. Затем определить минимальный объём вычислений, необходимый для его достижения.**

RFR — предлагаемая инженерная методология, а не заявление о научной новизне или доказанной универсальности.

## Фундаментальное правило RFO/1 — 17.12.2026
**НЕТ СМЫСЛА НИЧЕГО ДЕЛАТЬ С НУЛЯ. БЕРИ ГОТОВОЕ И ОПТИМИЗИРУЙ ПОД СВОИ НУЖДЫ, ПАРАМЕТРЫ И ЖЕЛЕЗО.**
Применяй [CBA v0.2 / RFO](constraint-based-adaptation.md): сначала поиск готового решения и готовой оптимизации, затем настройка, замена или композиция, проверка причинного эффекта на целевом железе. Новая реализация — только для обоснованного пробела после ограниченного поиска. Сохраняй качество, права, лицензии и откат. Гипотеза эффективности требует измерений.


## ITR/1 — Intention-First Trajectory Search / Поиск траекторий от намерения (18.12.2026)

**Автор исходной идеи:** Денис Коновалов. Расширение RFR, GEM и RCE. Статус: гипотеза, экспериментально не проверена.

> Главное не реализация, главное цель и намерение. Надо подстроиться под результат. Не пытаться понять всё своими силами, а сделать рандомайзер, и когда он найдёт решение, уже потом выяснить, как это произошло. Жизнь — последовательность шагов, как шахматная партия: если смоделировать целую последовательность заранее, можно обнаружить путь до его реального прохождения.

### Принцип

Намерение задаёт зачем, цель — что получить, реализация — заменяемый способ. Не фиксировать архитектуру заранее. Сначала искать готовый результат и готовые поисковые механизмы, затем делегировать генерацию и проверку траекторий. Подстраивать реализацию под проверенный результат, а не изменять критерии задним числом. Отделять обнаружение от объяснения: успешное решение может быть найдено до понимания механизма.

### Исполнимый алгоритм

1. Зафиксировать состояние A, намерение, цель B, независимые критерии приёмки, ограничения, бюджет и разрешения.
2. Найти готовое решение целиком, затем готовые инструменты, модели среды и операторы действий. Не писать собственный рандомайзер, если подходит готовый.
3. Представить задачу как граф состояний и переходов. Генерировать целые допустимые последовательности действий случайным, смешанным или эвристическим поиском. Сохранять seed, параметры, все попытки и фактические переходы.
4. Симулировать траектории до результата в пределах бюджета; независимые попытки распараллеливать. Реальные действия выполнять только при наличии разрешений и необходимых проверок.
5. Отобрать кандидатов по заранее заданным критериям, включая стоимость и риски. При отсутствии успеха вернуть NONE, а не менять цель ради совпадения.
6. Восстановить успешную траекторию из журнала, сформулировать причинные гипотезы; проверить альтернативные объяснения и исключить случайное попадание.
7. Повторить путь на независимых данных или в контролируемой реальной среде. Убрать лишние действия только после проверки сохранения результата.
8. Сохранить подтверждённый алгоритм, условия применимости, неудачи, затраты и границы переноса. При изменении реальности пересчитать маршрут.

### Шахматная аналогия

Не обязательно вручную изобретать каждый ход: движок исследует варианты продолжения партии, оценивает позиции и выбирает ход. Поиск полной траектории в модели не равен знанию будущего: противник, неизвестные события и неточная модель требуют перепланирования. Для жизни это метафора планирования, не доказательство предопределённости. Полный перебор часто невозможен; случайный поиск не гарантирует успеха.

### Проверка

Сравнить ручное последовательное решение, равномерный случайный поиск, направленный поиск и смешанный режим при одинаковом бюджете. Метрики: доля достигнутых целей на новых задачах, человеко-минуты, полные вычислительные затраты, воспроизводимость, ошибки и перенос. Отдельно проверять качество модели среды и разницу между симуляцией и реальностью. Не выдавать постфактум объяснение за доказанную историю или причинность.

### Связи

[GEM](goal-to-execution-methodology.md), [RCE](randomized-context-exploration.md), [PRL](path-reconstruction-learning.md), [RCF](reverse-causal-forecasting.md), [Reuse-first](reuse-first-research.md), [Game Algorithm Transfer](game-algorithm-transfer.md).

### English

Intention and goal take precedence over implementation. Reuse existing solutions and search tools; generate and evaluate complete candidate action trajectories in a bounded simulator, select independently verified outcomes, reconstruct the logged successful path, test causal explanations and reproduce before reuse. Adapt implementation to the verified outcome, not acceptance criteria to accidental success. Chess is an analogy for planning, not a claim that the future can be known. Random search is a candidate baseline, not a guaranteed solver.
