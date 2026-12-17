# Cross-Domain Optimization (CDO)

**Author:** Denis Konovalov  
**Version:** 1.0

## Principle
A computational problem may already have been solved in another, more mature technological domain. Transfer the underlying mechanism rather than reinventing it.

1. Decompose the target architecture into operations, dependencies and data flows.
2. Profile the system and describe the bottleneck independently of its domain.
3. Find mature technologies with equivalent constraints: networking, operating systems, databases, compilers, filesystems, processors or game engines.
4. Study their algorithms, source code and research. Check whether the transfer already exists.
5. Map assumptions and constraints; adapt a specific mechanism rather than copying the whole technology.
6. Compare against a baseline under equivalent workloads, measuring speed, accuracy, memory and overhead. Reject transfers that do not help.

## Examples
| Mature mechanism | Candidate AI application |
| --- | --- |
| Routing | Selection of computation blocks |
| QoS | Request prioritization |
| Load balancing | CPU worker scheduling |
| Sliding window | Bounded context management |
| Congestion control and backpressure | Adaptive request admission and queue control |
| Zero-copy | Avoiding redundant tensor copies |
| Pipelining | Overlapping independent stages |
| Database caching | Reusing intermediate results |

These are candidate mappings, not claims of novelty or guaranteed speedups. Several already exist in AI systems. Network throughput mechanisms do not necessarily reduce single-request inference latency.

## Русская версия — межотраслевая оптимизация

1. Разбери систему на операции, зависимости и потоки данных.
2. Измерь нагрузку и опиши узкое место без привязки к исходной области.
3. Найди зрелую технологию с аналогичной проблемой: TCP/IP, ядро Linux, базы данных, компиляторы, файловые системы, процессоры, игровые движки.
4. Изучи алгоритмы, код и научные работы. Проверь, не выполнен ли такой перенос ранее.
5. Сопоставь ограничения и адаптируй конкретный механизм, а не технологию целиком.
6. Сравни результат с исходной системой по скорости, точности, памяти и накладным расходам.

Например, управление перегрузкой и обратное давление из сетевых систем можно исследовать для управления очередями запросов к ИИ; zero-copy — для уменьшения копирования тензоров; балансировку нагрузки — для распределения задач между CPU. Ускорение передачи данных не равнозначно ускорению вычисления одного запроса.

**Не изобретай алгоритм, пока не проверил, не существует ли он в другой технологической области.**

CDO отличается от RAM: здесь источником аналогии служат зрелые инженерные технологии. Совместно с NFR метод позволяет искать потенциально неисследованные переносы, но научную новизну необходимо обосновывать отдельно.


## Cross-layer analogy and reverse method discovery — 17.12.2026
Автор исходной идеи: Денис Коновалов. Расширение CDO/RAF/MPU/RCO, не заявление о мировой новизне. Принцип: если механизм трудно найти на текущем уровне, переходи к подсистеме, надсистеме или другой области; если самостоятельно нашёл механизм, используй его как поисковый ключ к существующей теории и семейству методов. Не считать, что буквально всё уже изобретено.
1. Определи конечную функцию, вход, выход, ограничения и измеримый baseline.
2. Сними отраслевые названия и опиши причинную структуру. Построй оси: уровни системы, время, области-доноры. Ищи функциональные, а не визуальные совпадения.
3. Если найден собственный механизм, запроси научные названия, синонимы, ближайшие исследования, исторические источники и связанные методы; различай точное совпадение, частичное соответствие и аналогию.
4. Расширь поиск по ссылкам, обзорам и классификациям; составь семейство альтернативных операторов с условиями, затратами и тестами. Применяй рекурсивно к самому способу поиска.
5. Сопоставь зависимости, интерфейсы, инварианты и несовместимости до переноса. Найди готовые реализации; проверяй оригиналы, лицензии и полномочия.
6. Проведи минимальный независимый тест, сравни с baseline; архивируй исходную ошибку, переход уровня, найденное общепринятое название, источники и результат. Если прироста нет, смени область или уровень; остановись по бюджету.
Проверенные библиографические ориентиры: Gentner, 1983, Structure-mapping theory, https://doi.org/10.1207/s15516709cog0702_3 — перенос отношений; TRIZ System Operator (Nine Windows), https://asq.org/quality-resources/nine-windows и https://www.mdpi.com/2076-3417/11/14/6476 — подсистема/система/надсистема × время; Design-by-Analogy, https://doi.org/10.3390/biomimetics9060344 — поиск доноров из разных областей; functional decomposition/task parallelism, https://virgilio.mib.infn.it/~marcoce/teaching/hpc4ai/content/main/parallel-computing/parallel-problems-decomposition.html — разные функции у исполнителей. Дополнительные кандидаты для поиска: actor model, pipeline, task DAG, work stealing, MapReduce, case-based reasoning, analogical retrieval, morphology/TRIZ, abstraction ladder. Не считать все методы эквивалентными.
Пример: CPU/память/передача данных → роли, локальная память, интерфейсы и диспетчеризация AGI. Автор сообщает о распределении ролей для параллельной работы на телефоне; измерения и реализация в данном анализе не проверены. Роли не гарантируют физический параллелизм; независимость, runtime, ресурсы и накладные расходы необходимы. Контрпример: зависимые операции нельзя ускорить простым распределением. Сравнить поиск в одной области с межуровневым поиском по времени, качеству кандидатов, воспроизводимости и сквозной эффективности. EN: change abstraction layers and donor domains, identify known names for independently discovered mechanisms, retrieve related method families and validate transfer. Proposed refinement; not experimentally validated.
