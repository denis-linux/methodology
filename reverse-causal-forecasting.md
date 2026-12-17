# Reverse Causal Forecasting (RCF) — Start at the end, unravel to the beginning

**Author:** Denis Konovalov  
**Version:** 1.1  
**Status:** Core proposed methodology; experimental validation pending.

## English

Extend Result-First Research (RFR): begin with a desired or existing outcome, then use AI to infer plausible preceding conditions, recursively, until the original need is identified. Instead of predicting what comes next, predict what could have come before.

### Procedure
1. Define the final outcome or working technology.
2. Ask AI what immediate prerequisites, actions, requests or needs could precede it.
3. Recursively ask the same question for each predecessor.
4. Preserve alternative causal chains, assumptions and evidence rather than forcing a single story.
5. Identify the original actor, task, motivation and initial action.
6. Reverse the reconstructed chain and test it in the forward direction using real tasks, user evidence and experiments.

### Example: AI container

```mermaid
flowchart TD
 A[Improved AI container] --> B[Tools and capabilities]
 B --> C[Requests requiring those capabilities]
 C --> D[Tasks generating those requests]
 D --> E[People or systems performing those tasks]
 E --> F[Original need and motivation]
```

The backward analysis identifies plausible applications and initial requirements for a technology already designed. Forward validation starts from a real need, generates requests, invokes the tools and measures the outcome.

### Distinction and limitations
RFR builds the end result first; RCF unravels its possible antecedents. PRL reconstructs an existing author's documented path; RCF can work from a hypothetical outcome without a known history. Related concepts include backcasting, backward chaining, abductive reasoning and retrodiction. AI-generated antecedents are hypotheses, not established historical facts or proof of causation. Validate competing chains independently. Compare with conventional requirements discovery by verified useful applications, time and false hypotheses.

## Русский

### Главная методика: прогнозирование в обратную сторону

Развитие принципа «Начинай с конца» (RFR). Сначала определяем или создаём конечный результат, затем используем прогнозирование ИИ, чтобы распутать цепочку до первоначальной потребности. Прогнозируем не то, что будет дальше, а то, что могло быть до.

### Алгоритм
1. Определи конечный результат или готовую технологию.
2. Спроси ИИ: какие условия, действия, запросы и потребности могли непосредственно предшествовать результату?
3. Для каждого предыдущего этапа повтори вопрос.
4. Сохраняй альтернативные причинно-следственные цепочки, предположения и доказательства.
5. Дойди до первоначального субъекта, задачи, мотивации и первого действия.
6. Разверни цепочку и проверь её в прямом направлении на реальных задачах, данных пользователей и экспериментах.

### Пример: контейнер ИИ

```mermaid
flowchart TD
 A[Улучшенный контейнер ИИ] --> B[Инструменты и возможности]
 B --> C[Запросы к этим инструментам]
 C --> D[Задачи, порождающие запросы]
 D --> E[Люди или системы, решающие задачи]
 E --> F[Первоначальная потребность]
```

Мы создали ИИ с инструментами. Теперь идём назад: какие запросы требуют этих инструментов? Какие задачи порождают запросы? Кто решает задачи и зачем? Так можно найти практический смысл готовой технологии и понять, с чего первоначально следовало начинать. Затем проверяем в прямом направлении: потребность → задача → запрос → инструмент → результат.

### Отличие и проверка
RFR начинает с реализации результата; RCF распутывает его возможные предпосылки. PRL восстанавливает документированный путь автора; RCF допускает гипотетический результат без известной истории. Близкие подходы: обратное планирование, обратный логический вывод, абдукция и ретродикция. ИИ не устанавливает фактическое прошлое одним прогнозом: возможны разные причины одного результата. Проверяй альтернативы независимо. Сравни метод с обычным выявлением требований по числу подтверждённых применений, времени и ложным гипотезам.

**Начинай с конца. Распутывай до начала. Проверяй от начала до конца.**


## Extended method: invention through reverse forecasting

Do not start by asking how to improve a finished technology. Ask what it must accomplish, who uses its output, what decision that output enables, and what original need generates that decision. Treat the finished artifact as the end of a hypothetical causal chain. Generate multiple possible predecessors, recursively, then reverse each chain and validate it with real users and evidence. Separately, assume the technology works perfectly and explore its downstream consumers and remaining bottlenecks. This outward purpose expansion is not historical retrodiction.

| Iteration | Existing or hypothetical result | Consumer | Purpose | Candidate opportunity |
|---|---|---|---|---|
| 0 | Weather forecast | Farmer, logistics operator | Decide when to act | Decision support |
| 1 | Decision support | Human or AI coordinator | Compare possible outcomes | Universal forecaster |
| 2 | Universal forecaster | AGI coordinator | Evaluate alternative plans | Forecast-assisted planning |
| 3 | AGI with recursive helpers | Research organization | Solve complex problems | Distributed research system |
| 4 | Distributed research system | Engineers | Turn knowledge into artifacts | Automated experimental engineering |
| 5 | Automated engineering | Product operators | Deliver useful outcomes | Goal and impact selection |

These are illustrative hypotheses, not a documented historical sequence or inevitable future. The weather example reflects the author's stated starting question; the subsequent branches are analytical extensions.

```mermaid
flowchart LR
 A[Original need] --> B[Actor and decision]
 B --> C[Task and request]
 C --> D[Technology]
 D --> E[Useful outcome]
 E -. Reverse inference .-> D
 D -.-> C
 C -.-> B
 B -.-> A
 E --> F[Next consumer]
 F --> G[Remaining unmet need]
 G --> H[Candidate invention]
 H --> I[Forward validation]
```

### AI working protocol and preview
Input: artifact, observed outcomes, known users, constraints, evidence and depth budget. For every node generate competing hypotheses about consumers, needs, prerequisites and alternative means. Record parent node, direction, evidence, uncertainty, falsification test and expected practical value. Merge duplicates, prune unsupported or low-value branches, stop at the depth budget or actionable validated need. Do not equate plausibility with probability. Output a table of iterations and a branching graph, then test selected chains forward. Compare with ordinary forward brainstorming and requirements discovery using confirmed needs, useful candidate inventions, time and false positives.

## Расширение: методология архитектора-изобретателя

Мы привыкли прогнозировать вперёд и улучшать уже созданный конечный продукт. Вместо этого сначала спроси: что этот продукт должен делать, кто использует его результат, какое решение принимает потребитель и какая исходная потребность порождает это решение? Рассматривай продукт как конец гипотетической причинной цепочки. Генерируй несколько возможных предшествующих звеньев, рекурсивно распутывай их до потребности, затем разворачивай цепочки и проверяй на реальных данных. Отдельно предположи, что технология совершенна, и исследуй её следующих потребителей и оставшиеся проблемы. Это расширение предназначения, а не восстановление фактического прошлого.

| Итерация | Результат | Кто использует | Зачем | Возможное изобретение |
|---|---|---|---|---|
| 0 | Прогноз погоды | Фермер, логист | Выбрать время действия | Поддержка решений |
| 1 | Поддержка решений | Человек или ИИ | Сравнить последствия | Универсальный прогнозист |
| 2 | Прогнозист | Координатор AGI | Оценить альтернативные планы | Планирование с прогнозированием |
| 3 | AGI с помощниками | Исследовательская организация | Решать сложные задачи | Распределённая исследовательская система |
| 4 | Исследовательская система | Инженеры | Превратить знания в технологии | Автоматизированная экспериментальная инженерия |
| 5 | Автоматизированная инженерия | Пользователи продуктов | Получить полезный результат | Выбор целей и оценка эффектов |

Это демонстрационные гипотезы, не доказанная история и не неизбежное будущее. Вопрос о потребителях прогноза погоды — исходный пример автора; остальные ветви предложены при анализе.

```mermaid
flowchart TD
 A[Готовый результат] --> B[Кто использует?]
 B --> C[Какое решение принимает?]
 C --> D[Какая задача порождает решение?]
 D --> E[Первоначальная потребность]
 E --> F[Альтернативные способы удовлетворения]
 F --> G[Проверка в прямом направлении]
 A --> H[Если технология совершенна]
 H --> I[Следующий потребитель]
 I --> J[Оставшаяся проблема]
 J --> K[Гипотеза нового изобретения]
 K --> G
```

### Как работал ИИ: воспроизводимый протокол
Вход: результат, известные пользователи, наблюдения, ограничения, источники и бюджет глубины. На каждом шаге строить альтернативные гипотезы, а не одну историю. Записывать родительское звено, направление, предположения, доказательства, неопределённость, способ опровержения и практическую ценность. Объединять дубликаты, отсекать неподтверждённые или малополезные ветви, останавливаться при достижении бюджета или проверяемой потребности. Выводить таблицу итераций и дерево, затем проверять выбранные цепочки в прямом направлении. Сравнить с обычным мозговым штурмом и выявлением требований по подтверждённым потребностям, полезным кандидатам на изобретения, времени и ложным гипотезам.

**Классификация:** методология концептуального проектирования, системной архитектуры и поиска изобретений. Научная новизна и эффективность пока не установлены; близкие подходы включают абдукцию, backcasting, обратное планирование и анализ средств и целей.


## Intention Chain Forecasting (ICF-C/1) — прогнозирование через цепочку намерений, 17.12.2026
Автор идеи: Денис Коновалов. Расширение RCF/BER/RTI/RID/BGP, не дубликат ICF/1 (Idea Capture First). Статус: спецификация, собственные эксперименты не выполнены, научная новизна не установлена.
**ПОЙМИ, КАКУЮ ПОТРЕБНОСТЬ ОБСЛУЖИВАЮТ НАБЛЮДАЕМЫЕ ДЕЙСТВИЯ, РЕКОНСТРУИРУЙ ВОЗМОЖНЫЕ НАМЕРЕНИЯ И ПРОГНОЗИРУЙ СЛЕДУЮЩИЕ ШАГИ УСЛОВНО, С УЧЁТОМ АЛЬТЕРНАТИВ.**
Предварительно прочитать MPG/1, RID/1.1 и PCG/1. Избегать ошибок подмены потребности средством, неподтверждённых причин и выдачи прогноза за факт.

### Семантический контракт
Блок мотивации: actor (чьи интересы?); need (какого состояния не хватает?); desire (предпочитаемое направление); intention (какого результата субъект намерен добиться?); goal (проверяемый целевой результат); idea (кандидат способа).
Блок исполнения: methodology (принцип выбора пути); architecture (структура функций и зависимостей); algorithm (операции); tools/resources (чем и при каких ограничениях); plan (порядок и условия); action (что реально сделано); result (измеренный эффект); feedback (удовлетворённость, остаточный дефицит, новые ограничения). Это граф, а не универсальная линейная психология. У каждого узла actor, time, source, evidence_status, alternatives, constraints, confidence_status. Несколько участников могут иметь конфликтующие потребности; не приписывать артефакту, рынку или Вселенной сознательное намерение.

### Алгоритм
1. Зафиксировать наблюдения с датой отсечения T, источник, субъект, текущую ситуацию и горизонт прогноза. Отделить объявленное от измеренного, отсутствие данных от отрицательного свидетельства.
2. Обратный проход: результат/функция → механизм → решаемое ограничение → задача → возможные цели → намерения → желания/потребности пользователей и иных участников. На каждом ребре указать вопрос «зачем?», свидетельство, альтернативную причину и способ опровержения. Не путать инженерную функцию с фактическим мотивом разработчика.
3. Сгенерировать несколько гипотез H, включая обычное объяснение (общая производительность, стоимость, конкуренция, случайность, инерция, смена цели) и unknown/other. Проверить по датированным документам, истории решений, поведению и независимым источникам; личные намерения подтверждать субъектом, когда это возможно и уместно.
4. Для каждой H построить прямой граф: потребность → желаемый эффект → цель → альтернативные планы → предпосылки → достижимые действия → наблюдаемые следствия. Использовать готовый планировщик, ограничения ресурсов и реальные зависимости; не считать рациональность, неизменность цели или наличие плана гарантированными.
5. Сопоставить наблюдения с предсказаниями альтернативных планов. При наличии калиброванной вероятностной модели обновлять P(H|O) пропорционально P(O|H)P(H), учитывать зависимость наблюдений, шум, скрытые действия, возможность обмана или смены цели. Без модели использовать порядковую оценку evidence strong/medium/weak/unknown, не выдумывать проценты.
6. Прогнозировать следующие действия и результаты с условиями: для каждого H определить выполнимые переходы, препятствия и признаки подтверждения/опровержения. Возможная формула смеси P(A_next|O)=sum_H P(A_next|H,O)P(H|O); неизвестные варианты сохранять. Выход: top-k альтернатив, горизонт, источники, условия, ожидаемые наблюдаемые признаки, неопределённость и no_forecast при недостатке сведений.
7. Зафиксировать прогноз до новых событий (ALG-0069); после каждого нового наблюдения обновить гипотезы и отдельно сохранить первоначальный прогноз. Больше информативных шагов может уменьшать неопределённость, но дублирующие, шумные или противоречивые данные не гарантируют роста точности.
8. Для собственной задачи применить RID: проверить, какая потребность действительно важна, предложить альтернативные цели и готовые способы удовлетворения. Для чужого продукта выводы только гипотезы, не чтение мыслей. Пригодность применения проверить минимальным экспериментом.
9. Оценивать на исторических срезах с запретом доступа к будущим данным и на проспективных событиях. Сравнить frequency/last-action baseline, обычный goal recognition и ICF-C с абляцией слоёв потребности, намерения и ресурсов. Метрики: top-k goal/next-action accuracy, log loss/Brier при числовых вероятностях, calibration, coverage, lead time, false inference, стоимость. Для проверки тезиса о количестве шагов измерять качество на префиксах 1,2,4,8 и учитывать пропуски/смены цели. Не обещать точное предсказание будущего.

### Научные аналоги, проверенные по опубликованным аннотациям
- Baker, Saxe, Tenenbaum (2009), Action understanding as inverse planning, https://doi.org/10.1016/j.cognition.2009.07.005 — байесовская реконструкция целей и убеждений.
- Ramírez, Geffner (2009), Plan Recognition as Planning, https://ijcai.org/proceedings/2009/296 — распознавание цели по наблюдаемым действиям через планирование.
- A Survey on Goal Recognition as Planning (2021), https://ijcai.org/proceedings/2021/616 — обзор семейства методов.
- Gutman (1997), Means–end chains as goal hierarchies, https://doi.org/10.1002/(SICI)1520-6793(199709)14:6%3C545::AID-MAR2%3E3.0.CO;2-7 — иерархии действий, эффектов и последствий. Дополнительный открытый обзор применения MEC: https://pmc.ncbi.nlm.nih.gov/articles/PMC8902408/.
Это опорные источники, не исчерпывающий обзор; перенос на технологические прогнозы требует теста.

### Пример NVIDIA (условный, без заявления о конкретной новой модели)
Наблюдаем специализированные матричные блоки и увеличение памяти. Функции: ускорение матричных операций, размещение данных. Возможные задачи: обучение, инференс, визуализация. Потребности пользователей: скорость, стоимость, ёмкость, энергоэффективность; производителя: конкурентоспособность, продажи, совместимость — гипотезы, а не подтверждённые частные намерения. Если доминирует ограничение памяти, условный следующий ход — улучшение ёмкости/пропускной способности, сжатие либо распределение; если вычислительное — новые форматы или блоки; если энергетическое — оптимизация эффективности. Отличать прогноз признаков от конкретного анонса. Проверять по спецификациям, бенчмаркам и будущим публичным релизам.
Контрпример: одна и та же архитектурная функция может обслуживать разные рынки, а дорожная карта измениться из-за поставок или спроса.

```mermaid
flowchart TD
 O[Наблюдаемые действия и результат] --> H[Альтернативные гипотезы потребностей и намерений]
 H --> P[Прямое планирование с ограничениями]
 P --> F[Условные прогнозы следующих действий]
 F --> Z[Заморозить прогноз]
 Z --> N[Новые наблюдения и независимая оценка]
 N --> H
```
EN: Infer competing needs, intentions and goals from observed actions and artifact functions; simulate feasible plans, predict conditional next actions, freeze forecasts, update from independent observations and evaluate calibration. More informative evidence can help, but no guarantee of monotonic accuracy or mind reading.


## TOF/1 — прогноз от инструмента как известной промежуточной точки
Если известен инструмент, а цель ещё не задана, использовать [Tool-to-Outcome Forecasting](object-first-utilization-methodology.md). Прямой проход строит достижимые эффекты и технологии, обратный — кандидаты потребностей и намерений, встречный — проверяет достаточность и альтернативы. Граф предпосылок и доказательства обязательны. Не путать прогноз возможностей с гарантированным будущим.
