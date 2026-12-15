# Fundamental Mechanism Discovery (FMD)

Author: Denis Konovalov

## Principle

Do not limit a mechanism to its original application. Extract its fundamental operation, identify its capabilities and limitations, and discover what else can be built with it.

Unlike Technology Repurposing Methodology (TRM), FMD starts with an abstract mechanism rather than a finished technology. Unlike CDO, its goal is not limited to optimization.

## Workflow

1. Select a fundamental mechanism.
2. Describe its inputs, outputs, capabilities, assumptions and limitations.
3. Identify existing applications.
4. Abstract away the original domain.
5. Find other problems whose requirements match the mechanism.
6. Explore combinations with other mechanisms.
7. Review existing solutions and literature; distinguish known applications from unverified hypotheses.
8. Build a minimal prototype using a suitable baseline.
9. Measure practical benefit, accuracy, latency, resource use and failure cases. Record negative results and repeat.

## Mechanism catalog

| Mechanism | Fundamental question | Applications |
|---|---|---|
| Prediction | What happens next? | Language, speech, video, scheduling, anomaly detection |
| Compression | What can be removed while preserving useful information? | Memory, compact models, pattern discovery |
| Search | Where is a suitable solution? | Retrieval, design, hypothesis discovery |
| Optimization | How can the result be achieved with fewer resources? | Runtime, scheduling, engineering |
| Classification | What is this? | Diagnostics, vision, detection |
| Causal inference | Why did this happen? | Fault diagnosis, experiments |
| Adaptation | How should the system change? | Continual learning, adaptive control |
| Abstraction | What is shared across different phenomena? | Knowledge transfer |
| Combination | What can be created by joining mechanisms? | Architecture and invention |
| Decomposition | Which parts can be solved independently? | Distributed computing, agents |
| Inverse design | What inputs produce the desired outcome? | Engineering, experiment design |

## Case study: prediction

Prediction maps observations to estimates of unknown or future outcomes. Autoregressive language generation is one application, not the entire mechanism.

Other applications: speech synthesis, video generation, weather and match forecasting, predictive maintenance, memory prefetching, adaptive CPU scheduling, anticipatory assistants, program failure prediction, robot motion, physiological forecasting, experiment outcome estimation and speculative task execution.

Example experiment: predict the next command from local command history, compare against frequency and recency baselines, measure top-k accuracy and latency, then test speculative preparation in a sandbox. Never execute consequential commands without authorization. Use chronological held-out evaluation and measure the cost of wrong predictions.

Combining perception, memory search, prediction, consequence evaluation, action and feedback can form an adaptive agent. Prediction alone does not establish reasoning, causality or general intelligence.

## Research record

For each candidate record: mechanism; target problem; input/output; existing work; hypothesis; baseline; prototype; metrics; limitations; result; next decision. Reject ideas with no measurable benefit. Scientific novelty requires literature review and evidence, not merely a new label.

---

# Методология исследования фундаментальных механизмов (FMD)

Автор: Денис Коновалов

## Основной принцип

Не ограничивать механизм его первоначальным назначением. Выделить фундаментальное действие, понять его возможности и ограничения, а затем выяснить, какие ещё технологии можно на его основе создать.

TRM ищет новые применения готовой технологии, CDO переносит оптимизации, а FMD исследует сам принцип и его возможные комбинации.

## Пошаговый алгоритм

1. Выбрать фундаментальный механизм.
2. Описать входы, выходы, возможности, предпосылки и ограничения.
3. Изучить существующие применения.
4. Абстрагироваться от исходной предметной области.
5. Найти задачи, требования которых соответствуют свойствам механизма.
6. Исследовать комбинации с другими механизмами.
7. Проверить готовые решения и научные работы, отделить известное от гипотез.
8. Создать минимальный прототип и выбрать базовый метод сравнения.
9. Измерить практическую пользу, точность, скорость, ресурсы и ошибки. Зафиксировать отрицательные результаты и повторить цикл.

## Каталог механизмов

| Механизм | Вопрос | Практическое применение |
|---|---|---|
| Прогнозирование | Что произойдёт дальше? | Язык, речь, видео, предупреждение аварий |
| Сжатие | Как сохранить главное, удалив лишнее? | Компактная память, модели, закономерности |
| Поиск | Где находится решение? | Научные гипотезы, проектирование, помощники |
| Оптимизация | Как получить результат дешевле? | Программы, процессоры, нейросети |
| Классификация | Что перед нами? | Диагностика, зрение, обнаружение угроз |
| Причинность | Почему это произошло? | Диагностика, проверка гипотез |
| Адаптация | Как измениться под новые условия? | Непрерывное обучение, управление |
| Абстрагирование | Что общего у разных явлений? | Перенос знаний |
| Комбинирование | Что получится при соединении известного? | Изобретения, архитектуры |
| Декомпозиция | Какие части задачи независимы? | Распределённые вычисления, агенты |
| Обратное проектирование | Что необходимо для заданного результата? | Проектирование технологий и экспериментов |

## Пример: прогнозирование

Языковая модель прогнозирует следующий токен. Но этим возможности прогнозирования не ограничиваются.

- Речь и видео: прогноз аудиофрагментов и кадров.
- Погода и спорт: оценка будущих состояний и результатов.
- Linux: прогноз нагрузки, адаптивное планирование, предварительная загрузка данных в кеш.
- ИИ-агенты: прогноз следующей команды, подготовка инструментов и задач заранее.
- Программы: предупреждение ошибок и отказов.
- Робототехника: прогноз движения и состояния среды.
- Медицина: прогноз физиологических показателей с обязательной клинической валидацией.
- Наука: прогноз результатов экспериментов и приоритизация гипотез.
- Симуляция: оценка возможных будущих состояний с учётом неопределённости.

### Минимальный эксперимент

На истории локальных команд предсказывать следующую команду. Сравнить с частотным прогнозом и прогнозом по недавним событиям. Измерить top-k точность, задержку, экономию времени и стоимость ошибочного прогноза. Использовать хронологически отделённую тестовую выборку. Проверять предварительную подготовку в изолированной среде; не выполнять значимые действия без разрешения.

## Комбинация механизмов

Восприятие → поиск в памяти → прогнозирование → оценка последствий → действие → обучение на результате → повторение.

Такая архитектура может служить основой адаптивного агента. Само по себе прогнозирование не доказывает наличие рассуждения, понимания причинности или общего интеллекта.

## Карточка исследования

- Механизм и его свойства.
- Целевая проблема, входы и выходы.
- Существующие решения.
- Проверяемая гипотеза.
- Базовый метод сравнения.
- Минимальный прототип.
- Метрики и ограничения.
- Результат и решение о продолжении.

Главный критерий — измеримая практическая польза. Научная новизна устанавливается отдельно через обзор литературы и экспериментальную проверку.
