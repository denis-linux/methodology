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
