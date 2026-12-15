# Reverse Causal Forecasting (RCF) — Start at the end, unravel to the beginning

**Author:** Denis Konovalov  
**Version:** 1.0  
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
