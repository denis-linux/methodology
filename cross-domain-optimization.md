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
