# Reverse Novelty Discovery (RND)

**Author:** Denis Konovalov  
**Version:** 1.1  
**Status:** Methodological hypothesis; validation pending.

## English

Study the mechanism of discovering novelty rather than merely the discovery. Combine RCF, PRL and NFR: begin with the claimed scientific contribution and reconstruct plausible antecedents until a transferable discovery technique emerges.

### AI prompt
You are a researcher of scientific discovery mechanisms. Read the conclusion, results and novelty claims first, then examine the full work and cited prior art. Do not merely summarize.
1. Identify the specific novelty claim and its evidence.
2. Establish what existed before the work.
3. Identify the precise difference from prior solutions.
4. Identify the intellectual or engineering operation that could produce that difference.
5. Reconstruct preceding knowledge, observations, decisions and actions recursively.
6. Locate the transition from existing knowledge to new knowledge.
7. Abstract a domain-independent discovery technique.
8. Propose applications in another domain.
9. Design an experiment to test the technique.

For each step cite page, section or source; distinguish documented actions, inferred steps and unknowns. Preserve competing explanations. A finished paper may omit failures and actual chronology. Do not invent the author's reasoning. Check whether novelty claims are supported by prior art.

### Research protocol
Analyze 10 dissertations as a pilot, then 100 if useful. Store contribution, prior baseline, transformation, reconstructed steps, evidence, uncertainty, alternative paths, reusable technique and test. Cluster recurring techniques; test on held-out research problems against ordinary literature search and brainstorming at equal budgets. Evaluate independently verified novelty, usefulness, reproducibility, time and false positives. Scale only after validation. Example: decomposition → abstract operation → cross-domain mechanism search → transfer → experiment. This is illustrative, not a verified historical reconstruction.

## Русский

Исследуй не только научную новизну, но и механизм её возникновения. Объедини RCF, PRL и NFR: начни с заявленного научного вклада и распутывай его предпосылки до извлечения переносимой техники поиска новизны.

### Универсальный промпт
Ты — исследователь механизмов возникновения научной новизны. Твоя задача — не пересказать работу, а восстановить процесс, который мог привести автора к открытию. Начинай с заключения, результатов и формулировок новизны, затем изучи полный текст и предшествующие работы.
1. Выдели конкретную научную новизну и её доказательства.
2. Определи, что существовало до работы.
3. Найди принципиальное отличие нового решения.
4. Определи интеллектуальную или инженерную операцию, которая могла дать это отличие.
5. Рекурсивно восстанови предшествующие знания, наблюдения, решения и действия.
6. Найди ключевой переход от существующего знания к новому.
7. Абстрагируйся от предметной области и сформулируй универсальную технику получения новизны.
8. Предложи применение техники в другой области.
9. Предложи эксперимент для проверки эффективности.

Для каждого шага указывай страницу, раздел или источник. Разделяй документированные действия, гипотетическую реконструкцию и неизвестное. Сохраняй альтернативные пути. Не выдумывай мысли автора: итоговая работа может не отражать фактическую хронологию и неудачи. Проверяй заявленную новизну по предшествующим работам.

### Исследовательский протокол
Начни с 10 диссертаций, затем при полезных результатах перейди к 100. Для каждой сохраняй вклад, исходный уровень знаний, операцию преобразования, реконструированные шаги, доказательства, неопределённость, альтернативы, универсальную технику и эксперимент. Группируй повторяющиеся техники. Проверяй на новых задачах, не использованных при извлечении техник, сравнивай с обычным поиском литературы и генерацией идей при равном бюджете. Метрики: независимо подтверждённая новизна, полезность, воспроизводимость, время и ложные гипотезы. Масштабируй только после проверки.

Условный пример: декомпозиция → абстрагирование операции → поиск механизма в другой области → перенос → эксперимент.

**Не пытайся сразу придумать открытие. Распутай уже сделанные открытия и извлеки техники, которые можно проверить на новых задачах.**


## Frontier Context Continuation (FCC) / Продолжение научного контекста

### English
Hypothesis: reconstructing research experience as sequential chat history may help an LLM continue an unresolved research trajectory. Context is external working memory, not weight training; more tokens alone do not guarantee better attention or intelligence.

1. Select the strongest relevant frontier paper, not merely the newest. Check subsequent papers, citations, patents and code for competing or superior solutions; record scope and date.
2. Reconstruct the path backwards from results to prerequisites, then order it forwards by causal dependencies.
3. Convert each atomic research decision into exactly one separate chat message. Include prior state, question, decision, rationale, experiment, observed result, source and uncertainty. Distinguish documented facts from inferred steps; never fabricate experimental outcomes or actual author dialogue.
4. Replay the reconstructed history as actual separate messages through a chat API where supported, clearly labeling it as reconstruction. Include competing paths and failed experiments. Preserve sources in external memory and retrieve relevant details when context limits require compression.
5. End at the verified candidate open problem. Ask the model for the next research action, alternatives, falsifiable hypothesis and minimal controlled experiment, not a fictional successful result.
6. Execute the experiment with tools or human assistance. Append actual results as the next message and continue; retain negative outcomes and checkpoints.
7. Recheck novelty against prior art and seek independent review.

Prompt: "Read the reconstructed research history. Continue from the last unresolved state. Do not repeat solved steps. Identify the next actionable experiment, explain its causal connection to prior evidence, specify baseline, metric and falsification criterion. Do not invent results. Wait for actual evidence before updating the history."

Benchmark: compare (A) original paper with direct ideation, (B) structured summary, (C) ordered multi-message history, (D) shuffled history, (E) ordered history with retrieval and real experimental feedback. Match model, evidence and token/compute budget where possible; vary context length separately. Measure independently assessed novelty, correctness, feasible hypotheses, successful experiments, tokens and time. The method is unvalidated; a literature search cannot establish an absolute frontier.

### Русский
Гипотеза: интеллект опирается в том числе на накопленный опыт. Восстановление исследовательского опыта в виде истории чата может помочь модели продолжить нерешённую задачу. Контекст — внешняя рабочая память, а не обучение весов; увеличение количества токенов само по себе не гарантирует улучшения внимания.

1. Найди наиболее передовую релевантную работу, не обязательно самую свежую. Проверь последующие статьи, цитирования, патенты и код. Зафиксируй область и дату поиска.
2. Распутай работу от результата до исходных предпосылок, затем упорядочь шаги по причинным зависимостям от начала к концу.
3. Каждое атомарное решение — ровно одно отдельное сообщение чата. Сохраняй исходное состояние, вопрос, решение, обоснование, эксперимент, наблюдаемый результат, источник и неопределённость. Разделяй факты и реконструкцию; не выдумывай результаты или реальные реплики автора.
4. Передай историю через API как последовательность отдельных сообщений, если интерфейс это поддерживает, с явной маркировкой реконструкции. Сохраняй альтернативы и неудачи. При переполнении контекста используй внешнюю память и выборочное извлечение источников.
5. Остановись на проверенном кандидате в нерешённую проблему. Попроси ИИ продолжить историю следующим исследовательским действием, гипотезой и минимальным экспериментом, а не выдуманным успехом.
6. Выполни эксперимент инструментами или с помощью человека. Добавь реальные результаты отдельным сообщением, сохрани отрицательные результаты и контрольные точки, продолжай цикл.
7. Повторно проверь новизну и получи независимую оценку.

Промпт: «Прочитай восстановленную историю исследования. Продолжи с последнего нерешённого состояния. Не повторяй решённые шаги. Предложи следующий конкретный эксперимент, объясни причинную связь с предыдущими результатами, укажи базовый метод, метрику и критерий опровержения. Не выдумывай результаты. Дождись реальных данных, прежде чем продолжать историю».

Бенчмарк: A — исходная статья и прямой поиск идей; B — структурированное резюме; C — последовательный чат; D — перемешанные сообщения; E — последовательный чат с поиском по памяти и реальной экспериментальной обратной связью. По возможности одинаковые модель, доказательства и бюджет токенов/вычислений; длину контекста варьировать отдельно. Метрики: независимая оценка новизны, корректность, реализуемость гипотез, успешные эксперименты, токены и время. Метод пока не проверен; абсолютную границу знаний гарантировать нельзя.

**Один шаг — одно сообщение. Продолжай исследование, а не начинай его заново.**


## Пошаговый учебный пример (иллюстративный)

1. Статья заявляет ускорение оператора.
2. Прочитать результаты и базовый метод.
3. Восстановить изменение и его предпосылки по тексту.
4. Выделить переносимый механизм.
5. Представить каждое решение отдельным сообщением.
6. Продолжить диалог гипотезой и проверить аналоги.

Это сценарий применения, а не отчёт о выполненном эксперименте.
