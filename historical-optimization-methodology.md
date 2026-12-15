# Historical Optimization Methodology (HOM)

**Author:** Denis Konovalov  
**Version:** 1.0

## English

Study historical software developed under severe hardware constraints, reconstruct its optimization decisions and transfer useful mechanisms to modern systems.

1. Find old games, demos, operating systems and embedded software, especially 3–4 KiB programs and sizecoding entries.
2. Recover source code, developer notes, technical analyses and original hardware constraints.
3. Reproduce the program where feasible; measure executable size, runtime memory, CPU cycles and output quality separately.
4. Identify why each technique worked: fixed-point arithmetic, lookup tables, procedural generation, specialized algorithms, compact representations, precomputation or hardware-aware data layout.
5. Extract the underlying principle and map it to a modern bottleneck.
6. Implement and benchmark against a modern baseline; retain only verified improvements.

Small binaries do not imply fast execution or low runtime memory. Compression and procedural generation can trade computation for storage. Check dependencies, portability, correctness and quality.

## Русская версия — историческая оптимизация

Изучай программы эпохи ограниченных вычислительных ресурсов, чтобы восстановить принципы оптимизации и перенести их в современные системы.

1. Найди старые игры, демосцену, ОС и встроенные программы, особенно программы размером 3–4 КиБ.
2. Найди исходники, объяснения авторов, технические разборы и характеристики исходного железа.
3. Воспроизведи работу; отдельно измерь размер файла, память, процессорные такты и качество результата.
4. Пойми, почему работали конкретные приёмы: арифметика с фиксированной точкой, таблицы значений, процедурная генерация, специализированные алгоритмы, компактные представления, предвычисления и размещение данных с учётом железа.
5. Выдели фундаментальный принцип и сопоставь его с современным узким местом, например в CPU-инференсе ИИ.
6. Реализуй перенос и сравни с современной базовой реализацией.

Малый размер файла не гарантирует высокой скорости или малого потребления памяти. Сжатие и процедурная генерация могут увеличивать вычислительные затраты. Проверяй качество, корректность и переносимость.

## Starting sources / Источники для начала

- [Four Kilobyte Art — Markku Reunanen](https://widerscreen.fi/numerot/2014-1-2/four-kilobyte-art/) — history and techniques of 4 KiB intros.
- [Optimize (1994), technical dissection](https://demo2.jeskola.net/optimize-analysis.html) — historical 4095-byte demo analysis.
- [Sizecoding source archive](https://github.com/ilmenit/sizecoding) — modern examples under extreme size constraints.
- [The 16-byte frontier](https://viznut.fi/texts-en/16-byte_frontier.html) — extreme program size reduction.

Combine with PRL, BDO and CDO. Use HOM during alternative exploration in UIC. Transfers are hypotheses until benchmarked.

**Изучи, как раньше обходились без мощного железа, и проверь, можно ли сегодня обойтись без лишних вычислений.**


## Пошаговый учебный пример (иллюстративный)

1. Изучить маленькую демосцену.
2. Найти исходники и условия запуска.
3. Определить роль процедурной генерации.
4. Измерить размер и время отдельно.
5. Перенести генерацию на тестовые данные современного проекта.
6. Сравнить память и вычисления.

Результат считается подтверждённым только после выполнения проверок; пример не является отчётом о проведённом эксперименте.
