# Bottleneck-Driven Optimization (BDO)

**Author:** Denis Konovalov  
**Version:** 1.0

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
