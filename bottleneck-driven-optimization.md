# Bottleneck-Driven Optimization (BDO)

**Author:** Denis Konovalov  
**Version:** 1.1

## Principle

Most sufficiently complex systems offer opportunities for optimization. Identify the actual computational bottleneck before attempting to improve it.

1. **Decompose the architecture.** Identify functional blocks, dependencies and data flows.
2. **Profile.** Measure latency, CPU usage, memory, I/O and other relevant resources under representative workloads. Identify expensive stages.
3. **Review with AI.** Ask an AI assistant to inspect the relevant code for redundant computation, inefficient algorithms and unnecessary operations. Verify its suggestions; neither human-written nor AI-generated code is guaranteed to contain inefficiencies.
4. **Change the computation.** When implementation-level optimization is insufficient, investigate alternative algorithms, approximations or ways to avoid computation entirely.
5. **Search research literature.** Examine doctoral dissertations, scientific papers and experimental implementations for algorithms applicable to the bottleneck. Compare multiple candidates.
6. **Validate.** Benchmark against the original implementation under equivalent conditions. Check correctness, accuracy and resource consumption.

## Example

Fast Inverse Square Root, popularized by Quake III Arena, illustrates how an alternative approximation can replace a conventional computation. Its suitability depends on hardware, accuracy requirements and available instructions. It should not be attributed solely to John Carmack.

## Research opportunities

Applying existing research algorithms to new architectures, workloads or hardware can reveal useful engineering improvements and research questions. Scientific novelty must be established separately through literature review and evidence.

## Русская версия — оптимизация через поиск узких мест

1. **Разобрать архитектуру.** Разделить систему на мелкие функциональные блоки, понять зависимости и потоки данных.
2. **Измерить нагрузку.** Провести профилирование на характерных задачах и определить, какие этапы потребляют больше всего ресурсов.
3. **Проверить код с помощью ИИ.** Попросить нейросеть найти лишние вычисления, неоптимальные алгоритмы и повторяющиеся операции. Проверить предложенные изменения экспериментально. Не считать наличие ошибок или неэффективности гарантированным.
4. **Изменить способ вычисления.** Если обычная оптимизация кода недостаточна, найти альтернативный алгоритм, допустимое приближение или способ исключить вычисление.
5. **Изучить научные работы.** Искать аспирантские работы, диссертации, статьи и экспериментальные реализации, которые помогут устранить конкретное узкое место. Проверять разные варианты.
6. **Проверить результат.** Сравнить исходную и оптимизированную версии по скорости, корректности, точности и потреблению ресурсов в одинаковых условиях.

Пример — Fast Inverse Square Root, получивший известность благодаря Quake III Arena: альтернативный способ приближённого вычисления обратного квадратного корня. Его нельзя однозначно приписывать одному Джону Кармаку, а выигрыш зависит от оборудования и требований к точности.

Для аспиранта применение опубликованных алгоритмов в новых условиях может стать источником исследовательских задач. При этом научная новизна требует отдельного обоснования.

**Не всегда нужно ускорять вычисление. Иногда нужно изменить способ вычисления или вообще исключить его необходимость.**


## Рекурсивный алгоритм оптимизации (Recursive Bottleneck Optimization)

Оптимизация — последовательный поиск и устранение наиболее существенного ограничения целевой метрики. Максимальная нагрузка не всегда означает максимальное влияние на задержку: необходимо учитывать критический путь, время ожидания, зависимости и долю общего времени выполнения.

### Пошаговая инструкция

0. Определить конечную цель: скорость, пропускная способность, память, энергопотребление или другая измеримая метрика. Зафиксировать требования к корректности.
1. Измерить исходную производительность (baseline) на репрезентативной нагрузке.
2. Провести профилирование всей системы: CPU, GPU, RAM, I/O, блокировки, ожидания, сетевые задержки.
3. Найти функцию, модуль, unit или операцию, которая сильнее всего ограничивает целевую метрику. Подтвердить причинную связь измерениями.
4. Изучить код, алгоритм, входные данные, зависимости и аппаратные ограничения этого узкого места.
5. Найти существующие реализации, альтернативные алгоритмы, научные работы и оптимизации под целевое оборудование.
6. Выбрать способ устранения: удалить ненужную операцию; заменить готовым более эффективным компонентом; изменить алгоритм; оптимизировать реализацию; предвычислить или кэшировать результат; распараллелить независимые операции; изменить архитектуру.
7. Реализовать минимальное проверяемое изменение. Сохранить исходную рабочую версию.
8. Проверить корректность и провести локальный и сквозной бенчмарк в сопоставимых условиях. Учитывать разброс измерений, прогрев, одинаковую нагрузку и параметры запуска.
9. Если улучшение подтверждено и обязательные метрики не ухудшились сверх допустимых границ, принять новую версию. Иначе откатить изменение или проверить другую гипотезу.
10. Повторно профилировать всю систему: после устранения старого узкого места ограничение может переместиться в другой модуль.
11. Повторять шаги 3–10 до достижения цели, исчерпания бюджета или устойчивого отсутствия значимых улучшений. Сохранять историю для последующего возобновления.

```mermaid
flowchart TD
 A["Цель и исходный бенчмарк"] --> B["Профилирование всей системы"]
 B --> C["Найти главное узкое место"]
 C --> D["Поиск готовых альтернатив и анализ кода"]
 D --> E["Удаление / замена / новый алгоритм / оптимизация кода / параллелизация"]
 E --> F["Реализация кандидата"]
 F --> G["Проверка корректности и сквозной бенчмарк"]
 G --> H{"Улучшение подтверждено?"}
 H -->|Нет| I["Откат и другая гипотеза"]
 I --> D
 H -->|Да| J["Сохранить новую рабочую версию"]
 J --> K{"Цель достигнута или бюджет исчерпан?"}
 K -->|Нет| B
 K -->|Да| L["Лучшая проверенная версия"]
 style J fill:#dcfce7,color:#111
```

### Приоритеты оптимизации

| Способ | Вопрос |
|---|---|
| Исключение вычисления | Нужно ли вообще выполнять эту операцию? |
| Замена | Есть ли готовая более эффективная реализация? |
| Изменение алгоритма | Можно ли уменьшить вычислительную сложность? |
| Изменение данных | Можно ли улучшить представление данных, локальность или сократить объём работы? |
| Оптимизация кода | Можно ли уменьшить копирования, аллокации, ветвления и накладные расходы? |
| Адаптация под железо | Можно ли использовать SIMD, кэш, подходящие инструкции и ускорители? |
| Параллелизация | Есть ли независимая работа и превышает ли выигрыш расходы на синхронизацию? |

Порядок не является обязательным: выбираем по результатам профилирования, ожидаемому сквозному эффекту, стоимости и риску.

### Закон Амдала: почему начинаем с узкого места

Если доля времени оптимизируемого участка равна p, а его локальное ускорение равно s, общее ускорение при неизменной остальной работе равно 1 / ((1-p) + p/s). Например, ускорение участка, занимающего 80% времени, в два раза даёт общее ускорение примерно 1,67 раза. Ускорение участка, занимающего 1% времени, даже до нулевой длительности даст не более примерно 1,01 раза. Для перекрывающихся операций и меняющейся нагрузки требуется учитывать критический путь и фактические измерения.

### Готовый промпт для ИИ

> Ты — рекурсивный инженер по оптимизации. Твоя задача — улучшать измеримую производительность системы, не нарушая обязательные требования.
>
> 1. Изучи исходный проект, целевое железо и задачу.
> 2. Проведи исходный бенчмарк и профилирование. Найди функцию, модуль или операцию, наиболее сильно ограничивающую целевую метрику.
> 3. Найди готовые более эффективные реализации, альтернативные алгоритмы и научные методы для этого узкого места.
> 4. Рассмотри исключение вычисления, замену компонента, изменение алгоритма, оптимизацию кода и распараллеливание.
> 5. Выбери наиболее обоснованное изменение, реализуй его и проверь корректность.
> 6. Сравни сквозную производительность с предыдущей версией. Не выдумывай измерения. Если нет доступа к профилировщику или железу, предоставь воспроизводимые команды и пометь результат как непроверенный.
> 7. Сохрани подтверждённое улучшение, исходную версию, отчёт и полный обновлённый проект; при регрессии откати изменение.
> 8. Снова профилируй всю систему и найди следующее узкое место.
> 9. Повторяй цикл в рамках бюджета. В обычном чате выполняй одну итерацию за ответ; непрерывная работа требует внешнего контроллера.
>
> Не оптимизируй наугад. Не принимай локальное ускорение за ускорение всей системы. Не создавай фиктивных улучшений.

### Автоматизация

```python
# Концептуальный псевдокод
current = load_project()
baseline = benchmark(current)
while budget_remaining() and not goal_reached(baseline):
    profile = profile_system(current)
    bottleneck = identify_limiting_component(profile)
    alternatives = search_existing_solutions(bottleneck)
    candidate = optimize(current, bottleneck, alternatives)
    report = test_and_benchmark(candidate)
    if acceptable(report, baseline):
        save_version(candidate, report)
        current, baseline = candidate, report
    else:
        log_rejection(candidate, report)
    checkpoint(current, baseline)
    if persistent_no_progress():
        break
```

Программа запускает профилировщики, тесты, бенчмарки и сохраняет версии. ИИ анализирует узкие места, ищет альтернативы и изменяет код. Человек задаёт цель, допустимые компромиссы и аппаратные ограничения. Примеры инструментов Linux: perf, flame graphs, time, strace, профилировщики памяти и специализированные профилировщики ускорителей.

## English summary — recursive optimization loop

Define the objective and correctness constraints; establish a baseline; profile the entire system; identify the component limiting the target metric; investigate existing alternatives; eliminate, replace, redesign or optimize the computation; validate correctness and end-to-end performance; accept or roll back; re-profile the entire system; repeat within budget until the target is met or progress stalls. Preserve working versions and measured results. Continuous execution requires an external controller.

Related: [Recursive Algorithm Creation](recursive-algorithm-creation.md), [New Product Creation](new-product-creation.md), [Multi-Criteria Improvement](multi-criteria-improvement-methodology.md).

**Главный принцип: профилирование → узкое место → поиск замены или улучшения → проверка → повторное профилирование.**

Автоматический контроллер описан концептуально, но не реализован. Неограниченное число итераций не гарантирует неограниченного ускорения.


## RAO — Recursive Architecture Optimization / Рекурсивная оптимизация архитектуры

Статус: проект расширения BDO для автоматического поиска пределов масштабирования; экспериментальная проверка ожидается.

**Принцип:** не добавляй ресурсы автоматически, пока не проверишь, можно ли исключить работу, изменить алгоритм или топологию. Система должна улучшать не только конфигурацию, но и собственный процесс поиска улучшений.

### Исполнимый цикл
1. Зафиксируй архитектуру, версии, бюджет ресурсов, качество, SLA и исходную нагрузку. Главная метрика — максимум устойчивых автономных юнитов при заданной интенсивности и качестве; дополнительная — успешно завершённые исходные задачи/с.
2. Создай инструмент для ИИ: Python-симулятор, машиночитаемые JSON-логи, воспроизводимые сценарии и HTML-визуализацию. Зелёный — резерв, жёлтый — 80–99%, красный — насыщение от 100%; отдельно показывай рост очереди и задержку.
3. Увеличивай число юнитов геометрически, затем уточняй границу бинарным поиском при монотонной зависимости. Проверяй разные интенсивности, всплески, неравномерность, отказы и рекурсивные запросы.
4. Найди ограничение по очередям, p95/p99, пропускной способности, CPU/GPU/RAM, сети, LLM, MCP, RAG и БД. Подтверди причинность контролируемым изменением одного ресурса. Не путай загрузку с влиянием на критический путь.
5. Сгенерируй кандидаты: исключение операции, локальное выполнение, кэширование адресов и проверенных ответов, дедупликация, P2P, иерархическая маршрутизация, асинхронность, переключение контекста, backpressure, компактный протокол, балансировка, gossip; затем при необходимости добавление ресурсов. Ищи готовые механизмы прежде создания новых.
6. Сравни кандидаты при одинаковых ресурсах, входных задачах, качестве и seed; отдельно измеряй эффект масштабирования оборудования. Учитывай служебный трафик, поиск адресов, NAT/relay, повторные запросы, устаревание кэша, безопасность и стоимость переключения контекста.
7. Прими только воспроизводимое улучшение без нарушения обязательных ограничений; иначе откати. Сохрани конфигурацию, код, логи, гипотезу, результаты и причины отклонения в GitHub.
8. Повтори профилирование и рост нагрузки. Если библиотека решений исчерпана, сформулируй новый алгоритм из наблюдаемой причины и готовых механизмов, проверь его как отдельного кандидата. Не разрешай непроверенному коду менять рабочую систему.
9. Продолжай до цели, лимита бюджета или отсутствия значимого прогресса; сохраняй checkpoint для возобновления. Бесконечная итерация означает повторяемость, а не бесконтрольный расход ресурсов.

```mermaid
flowchart TD
 A[Baseline] --> B[Рост нагрузки]
 B --> C[Диагностика и проверка причины]
 C --> D[Генерация кандидатов]
 D --> E[Сравнение при равных ресурсах]
 E --> F{Улучшение доказано?}
 F -->|Нет| G[Откат и запись опыта]
 G --> D
 F -->|Да| H[Сохранение версии и логов]
 H --> B
```

### Пример AGI: автономные телефоны
Каждый телефон — автономный Unit с собственной LLM, MCP, RAG и личной БД. Локальная работа предпочтительна; коллеги отвечают собственными LLM. Общая рабочая БД не требуется. Сравнить центральный relay, иерархию и прямое P2P с каталогом адресов и ограниченным кэшем. Сохранять правила делегирования AGI. Прямое соединение не устраняет физические сетевые маршрутизаторы и может требовать relay.

При N телефонах и r межюнитных обращениях в минуту исходный поток запросов и ответов равен 2Nr/60 сообщений/с. При доле локально устранённых обращений l и доле прямых соединений d поток полезных сообщений через центральный relay равен 2Nr(1-l)(1-d)/60; служебный трафик учитывается отдельно. Например, N=1 млн, r=6, l=0.5, d=0.95: 200000 → 5000 сообщений/с через relay (−97.5% условно). Это гипотетический расчёт, не измеренный выигрыш. Локальное выполнение также может увеличить вычислительную нагрузку.

### Контракт инструмента для ИИ
Вход: архитектура, workload, hardware budget, SLA, seeds, диапазон N. Выход: baseline, first_saturation, causal_test, candidates, resource_cost, quality, p99, completed_root_tasks_sec, max_stable_units, rejected_reasons, next_hypothesis, checkpoint. Отличать аналитические оценки от измерений; калибровать на реальных телефонах и сетевых тестах. Скрипт запуска публиковать на GitHub, выдавать одну команду; отчёты сохранять в Downloads с абсолютными путями. HTML показывает ту же модель, а не независимые вымышленные показатели.

### English
RAO extends BDO into a repeatable architecture search loop: freeze resource and quality constraints, progressively increase load, identify and causally validate saturation, generate alternative mechanisms, compare under equal budgets, accept only verified improvements, otherwise roll back, record evidence and repeat. Optimize useful completed root tasks and maximum stable unit count, not message volume alone. Prefer eliminating unnecessary work and routing traffic over adding hardware. For autonomous mobile agents preserve private local memory and local inference; compare central relay, hierarchical routing and direct peer communication with realistic discovery and relay overhead. Export machine-readable logs and a synchronized visualization. Generate new candidate algorithms when known mechanisms are exhausted, but validate before deployment. Stop or checkpoint on budget exhaustion or lack of progress. Proposed methodology, not an empirically validated self-improving system.

Related: [RSE](recursive-system-engineering.md), [MDM](methodology-discovery-methodology.md), [UIC](universal-improvement-cycle.md).

### RAO — защита от круговой проверки (кандидат)
Если оптимизатор выбирает конфигурацию по аналитической модели, повторный расчёт этой же модели проверяет арифметику, но не эффективность архитектуры. Разделить подбор кандидата и независимый дискретно-событийный либо аппаратный тест; включить контрпример, где снижение relay-трафика ухудшает завершение исходных задач из-за локального насыщения. Проверять сохранение инварианта владения состоянием во всех представлениях модели. Источник: [ретроспектива AGI](https://github.com/denis-linux/research/blob/main/studies/agi-autonomous-scaling/record.json). Экспериментальная проверка ожидается.

## Functional placement and pipeline extension (candidate)
Separate function, implementation and host. Measure stage service times and critical path; compare serial, replicated monolithic, and pipelined execution under matched resource and quality budgets. Use bounded queues and backpressure; measure throughput, p95 latency, energy and coordination overhead. If local optimization plateaus, test adjacent levels (operation, algorithm, role, host, flow, learning). Example: two 5 s stages, 100 independent requests, ideal pipeline 505 s versus serial 1000 s, not a benchmark. Counterexample: dependent requests or network overhead can eliminate gains. See https://github.com/denis-linux/research/blob/main/studies/agi-distributed-pipeline-plasticity/README.md. Independent evaluation pending.

## Фундаментальное правило RFO/1 — 17.12.2026
**НЕТ СМЫСЛА НИЧЕГО ДЕЛАТЬ С НУЛЯ. БЕРИ ГОТОВОЕ И ОПТИМИЗИРУЙ ПОД СВОИ НУЖДЫ, ПАРАМЕТРЫ И ЖЕЛЕЗО.**
Применяй [CBA v0.2 / RFO](constraint-based-adaptation.md): сначала поиск готового решения и готовой оптимизации, затем настройка, замена или композиция, проверка причинного эффекта на целевом железе. Новая реализация — только для обоснованного пробела после ограниченного поиска. Сохраняй качество, права, лицензии и откат. Гипотеза эффективности требует измерений.
