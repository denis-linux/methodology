# Technology Repurposing Methodology (TRM)

**Author:** Denis Konovalov  
**Version:** 1.0

## Principle

Find new problems for existing solutions. Abstract a technology from its original purpose and explore alternative applications of its underlying capabilities.

1. Select an existing technology.
2. Study its history, original purpose, implementation and subsequent uses.
3. Identify its fundamental operations, inputs, outputs, assumptions and constraints.
4. Investigate documented applications outside its original domain.
5. Generate alternative applications and rank them by practical value and feasibility.
6. Search prior work to assess potential novelty.
7. Adapt an existing implementation, test against relevant baselines and measure practical benefit.

## Example: weather forecasting

Weather forecasting models estimate future states of dynamic systems. Candidate transfers include server load, thermal management, traffic and predictive operating systems. Existing approaches such as ensemble Kalman filtering, Fourier neural operators, FourCastNet and MeshGraphNets are candidates for investigation, not interchangeable solutions. Domain-specific training, state representation and validation may be necessary.

For predictive Linux resource management, collect CPU, RAM, I/O, network and process metrics; predict future overload; compare with simple forecasting baselines; evaluate safe proactive resource management against reactive policies. Model Predictive Control (MPC) is a relevant established approach. Forecasting alone does not establish effective control.

GPUs illustrate repurposing: hardware widely used for graphics and games also supports parallel computation for AI.

TRM starts with a technology and searches for problems; CDO starts with a problem and searches for transferable technology. Combine TRM with NFR to assess novelty and RUR to reuse implementations.

## Русская версия — альтернативное применение технологий

Необязательно создавать новую технологию. Найди готовую и посмотри на неё с другой стороны. Ищи не только решения задач, но и новые задачи для готовых решений.

1. Найди существующую технологию.
2. Изучи историю создания, первоначальное назначение, реализацию и последующие применения.
3. Абстрагируйся от назначения: определи фундаментальные операции, входы, выходы, предположения и ограничения.
4. Изучи задокументированный опыт применения в других областях.
5. Предложи альтернативные применения, оцени пользу и реализуемость.
6. Проверь существующие исследования и потенциальную научную новизну.
7. Адаптируй готовую реализацию, проведи эксперимент и сравни с базовыми решениями.

### Пример

Графические процессоры, массово применявшиеся для игр, оказались полезны для параллельных вычислений в ИИ.

Если абстрагироваться от погоды, прогнозирование представляет собой оценку будущего состояния динамической системы. Возможные применения: нагрузка серверов, перегрев электроники, дорожное движение и предиктивное управление ОС. Кандидаты для изучения: ансамблевый фильтр Калмана, Fourier Neural Operator, FourCastNet, MeshGraphNets. Эти методы различаются и могут требовать адаптации, обучения и проверки.

Для Linux: собрать метрики CPU, RAM, I/O, сети и процессов; прогнозировать перегрузку; сравнить с простыми прогнозными моделями; проверить безопасное упреждающее управление ресурсами относительно реактивного подхода. Изучить существующее направление Model Predictive Control (MPC). Сам прогноз не гарантирует эффективного управления.

Примеры являются направлениями исследования, а не подтверждёнными результатами или заявлениями о новизне.

TRM начинается с технологии и ищет задачи; CDO начинается с задачи и ищет технологию. Используй NFR для проверки новизны и RUR для поиска готовых реализаций.

**Найди готовую технологию. Пойми её суть. Найди, где ещё она может быть полезна.**


## Расширение: от технологии к проверенной роли
[OFU](object-first-utilization-methodology.md) добавляет проверку реальных потребностей, сравнение альтернативных применений по полной стоимости, контракт роли и цикл её развития. TRM остаётся методом генерации применений; OFU управляет их выбором и проверкой.
