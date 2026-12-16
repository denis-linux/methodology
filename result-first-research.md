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
