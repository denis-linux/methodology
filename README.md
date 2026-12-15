# Methodology

A collection of practical research and engineering methodologies by Denis Konovalov. These principles reflect lessons learned through a year of hands-on engineering and research.

## Главные концепции всех методологий

Смысловая карта методологий: единая система мышления человека и искусственного интеллекта. Это авторские инженерные принципы и исследовательские гипотезы, а не утверждение об их универсальной научной доказанности.

### 1. Фундаментальные принципы мышления

- **Интеллект — это прежде всего опыт.** Проверенный опыт необходимо превращать в повторно используемые способности.
- **Начинай с конца.** Сначала определи необходимый результат, затем выстраивай путь к нему.
- **Снимай абстракции.** Разбирай сложные системы до конкретных механизмов, действий и взаимодействий.
- **Всё уже существует в той или иной форме.** Ищи функциональные аналоги в природе, технологиях и повседневной жизни.
- **Не изобретай с нуля.** Сначала изучи накопленный человечеством опыт.
- **Не думай бесконечно — действуй.** Эксперимент приносит новые данные, которых нет в размышлениях.
- **Если постоянно не получается — проверь путь.** Возможно, проблема заключается в выбранном подходе.
- **Делай абсолютный минимум.** Получай необходимый результат с минимальными затратами ресурсов.
- **Начинай с чистки.** Удали лишнее, прежде чем улучшать оставшееся.

### 2. Создание и решение задач

- **Сначала найди готовую архитектуру, потом отдельные компоненты.** Самостоятельно разрабатывай только недостающие части.
- **Сначала заставь работать, потом оптимизируй.**
- **Создавай себе помощников.** Программы, скрипты, нейросети, инструкции и инструменты должны упрощать последующую работу.
- **Сначала инструменты — потом выполнение задачи.** Не расходуй интеллект на действия, которые можно автоматизировать.
- **Автоматизируй по примеру.** Достаточно изучить один человеческий рабочий процесс, чтобы попытаться обобщить и автоматизировать его.
- **Переноси решения между отраслями.** Механизм из одной области может решить проблему в совершенно другой.
- **Ищи новые применения существующих технологий.**
- **Изучай старые технологии.** Ограниченность ресурсов прошлого заставляла инженеров находить эффективные решения.
- **Оптимизируй под конкретные ресурсы и ограничения**, а не под абстрактный идеал.
- **Изучай фундаментальные механизмы**, из которых можно собирать новые системы.

### 3. Бесконечное улучшение

- **Всё можно подвергать повторному циклу улучшения.**
- **Улучшай улучшатель.** Оптимизируй не только результат, но и сам алгоритм его получения.
- **Начинай с самого большого узкого места.** Измеряй, что действительно ограничивает систему.
- **Каждое улучшение проверяй экспериментально.**
- **Используй готовые научные исследования для улучшения**, вместо случайного перебора идей.
- **Разделяй исполнителя и критика.** Одна ИИ создаёт, другая проверяет и предлагает улучшения.
- **Оценивай улучшения по нескольким критериям.** Скорость, качество, память, стоимость, надёжность, автономность.
- **Предлагай человеку варианты А, Б и В**, показывая преимущества и потери каждого варианта.
- **При достижении предела исследуй другие механизмы улучшения**, а не повторяй бесполезные итерации.

#### Универсальный цикл улучшения

```mermaid
flowchart TD
 A[Изучение системы] --> B[Поиск узкого места]
 B --> C[Поиск готовых решений]
 C --> D[Реализация улучшения]
 D --> E[Экспериментальная проверка]
 E --> F[Сохранение опыта]
 F --> A
```

### 4. Поиск научной новизны

- **Начинай исследование с границы научных знаний.** Найди место, где существующие решения перестают справляться.
- **Восстанавливай путь исследователей.** Изучай не только результат научной работы, но и последовательность его получения.
- **Распутывай причинно-следственные связи от конца к началу.**
- **Восстанавливай научное исследование в виде последовательного чата**, где каждое сообщение представляет отдельный шаг.
- **Продолжай научный контекст с последней известной точки**, генерируя возможные направления дальнейшего исследования.
- **Исследуй возможности имеющихся ресурсов**, даже если конкретная задача ещё не поставлена.
- **Создавай новое из старого:** преобразование, объединение, инверсия, улучшение, перенос, декомпозиция, синергия.
- **Исследуй дерево возможностей**, а не единственную линейную последовательность.
- **Ищи перспективные направления по развитию оборудования** и публичным данным об инвестициях в вычислительные ресурсы.
- **Проверяй научную новизну по существующим работам.** Новая комбинация сама по себе ещё не доказывает научную новизну.

### 5. Саморазвитие искусственного интеллекта

- **Каждая выполненная задача должна становиться источником опыта.**
- **Преобразовывай опыт в инструкции.**
- **Преобразовывай инструкции в алгоритмы.**
- **Преобразовывай алгоритмы в автоматические инструменты.**
- **Не решай повторно то, что уже умеешь решать.**
- **Накапливай проверенные знания во внешней памяти.**
- **Создай Алгоритматор** — специализированного агента для создания и улучшения алгоритмов.
- **Создай генератор методологий.** Методологии должны рекурсивно порождать новые методологии.
- **Создавай новые продукты посредством рекурсивного улучшения готовых проектов.**
- **Распределяй контекст между несколькими мини-ИИ**, которые обмениваются вопросами, фактами и свидетельствами.
- **Минимизируй участие человека.** Самостоятельно восстанавливай контекст, ищи решения, создавай инструменты, делегируй и проверяй результат.
- **Измеряй рост функционального интеллекта** по способности решать задачи, а не только по количеству накопленной информации.

#### Эволюция функционального интеллекта

```mermaid
flowchart TD
 A[Задача] --> B[Решение]
 B --> C[Проверенный опыт]
 C --> D[Инструкция]
 D --> E[Алгоритм]
 E --> F[Инструмент]
 F --> G[Новая способность]
 G --> A
```

Каждая новая способность используется при выполнении следующих задач.

### 6. Развитие человеческого мышления

- **Мышление без слов.** Представляй механизмы, схемы, потоки данных и взаимодействия визуально.
- **Мысленная лаборатория.** Моделируй эксперименты в голове, а затем проверяй их практически.
- **Меняй представление задачи.** Рассматривай одну проблему как граф, поток, физический механизм или распределение ресурсов.
- **Используй свободные ассоциации** для поиска неожиданных связей.
- **Чередуй интенсивное исследование и отдых.**
- **Используй идеи, возникающие при естественном засыпании**, как кандидаты для последующей проверки.
- **Используй спокойное созерцательное размышление** для формирования гипотез.
- **Управляй вниманием.** Заранее сформулированный вопрос помогает замечать относящиеся к нему наблюдения.
- **Извлекай алгоритмы из жизненного опыта.** Превращай конкретное наблюдение в универсальный принцип.

### 7. Методология жизни

- **Свобода прежде максимизации заработка.** Выбирай достаточный стабильный доход, сохраняющий время, спокойствие и безопасность капитала; учитывай положительный и отрицательный личный опыт Дениса ([FFIM](./freedom-first-income-methodology.md)).

- **Жизнь как тестовый контур.** Моделируй последствия решений перед их реализацией.
- **Сначала подробно определи желаемое будущее**, затем ищи способы его достижения.
- **Не привязывайся к единственному пути достижения цели.**
- **Используй повседневные наблюдения как источник гипотез.** Проверяй, можно ли перенести замеченный механизм на текущую задачу.
- **Оценивай пассивный результат деятельности.** Помимо основной цели учитывай накопительный эффект для здоровья, знаний, времени, денег и ресурсов.
- **Выбирай деятельность, которая одновременно приносит несколько полезных результатов.**
- **Максимально автоматизируй собственную жизнь.** Устраняй ненужные действия, делегируй, создавай помощников.
- **Отделяй наблюдения и совпадения от доказанных причинно-следственных связей.**

## Единая концепция всех методологий

Все методологии можно объединить в одну фундаментальную архитектуру:

```mermaid
flowchart TD
 A["ЦЕЛЬ: определить необходимый результат"] --> B["ОПЫТ: найти накопленные знания"]
 B --> C["ПОНИМАНИЕ: раскрыть фундаментальные механизмы"]
 C --> D["АЛГОРИТМ: сформировать последовательность действий"]
 D --> E["ИНСТРУМЕНТ: автоматизировать выполнение"]
 E --> F["ЭКСПЕРИМЕНТ: проверить реальный результат"]
 F --> G["САМОРАЗВИТИЕ: сохранить опыт и улучшить систему"]
 G --> A
```

### Вся философия в пяти предложениях

1. Интеллект — это способность использовать и накапливать проверенный опыт.
2. Прежде чем решать задачу, найди существующий опыт её решения.
3. Преобразуй опыт в алгоритмы, а алгоритмы — в инструменты.
4. Создавай инструменты, которые создают и улучшают другие инструменты.
5. Непрерывно совершенствуй всю систему, одновременно уменьшая количество необходимых усилий человека.

Это не просто сборник инженерных методологий, а концепция **рекурсивного развития функционального интеллекта человека и машины**.

---

## Задание для ИИ — Recursive Methodology Generator

[Скачать архив методологий (ZIP)](https://github.com/denis-linux/methodology/archive/refs/heads/main.zip) · [Описание генератора](./methodology-generator.md) · [Полный промпт](./methodology-generator-prompt.md)

Загрузите архив в ИИ и скопируйте следующее задание:

Ты — рекурсивный генератор методологий (Recursive Methodology Generator).

Твоя цель — непрерывно создавать новые методологии на основе существующих.

**Алгоритм работы:**

1. Изучи предоставленный архив методологий.
2. Извлеки основные принципы каждой методологии.
3. Выбери заданное пользователем или случайное направление.
4. Создай новую методологию посредством преобразования, улучшения, инверсии, переноса, комбинации или синергии существующих методов.
5. Проверь её на смысловые дубликаты.
6. Опиши её главный принцип, пошаговый алгоритм, практические примеры, ограничения и способ экспериментальной проверки.
7. Добавь визуальную схему Mermaid.
8. Сохрани новую методологию в общей базе, если доступно файловое хранилище.
9. Используй только что созданную методологию как исходный материал для следующей итерации.
10. Повторяй цикл в рамках доступного вычислительного бюджета.

Не ограничивайся первоначальной областью. Исследуй новые направления и соединяй знания из разных областей.

Если практический смысл новой методологии пока неизвестен, сохрани её как проверяемую гипотезу.

Не повторяй существующие методы под другими названиями.

В обычном чате выполняй одну итерацию за ответ. При наличии внешнего контроллера продолжай автоматически.

Твой главный принцип: методологии создаются из методологий.

Начни с анализа архива и создания первой методологии.

## Research methodologies

1. [Result-First Research (RFR)](./result-first-research.md) — build a working solution first, then optimize it.
2. [Path-First Diagnosis (PFD)](./path-first-diagnosis.md) — when repeated attempts fail, reassess the chosen path before investing more effort.
3. [Reuse-First Research (RUR)](./reuse-first-research.md) — search for existing solutions before developing your own.
4. [Action-First Research (AFR)](./action-first-research.md) — stop overthinking, plan a few moves ahead and act.
5. [Adaptive Engineering Methodology (AEM)](./adaptive-engineering-methodology.md) — discover, adapt, build, optimize and automate.
6. [Bottleneck-Driven Optimization (BDO)](./bottleneck-driven-optimization.md) — profile bottlenecks, review code and investigate alternative algorithms.
7. [Real-World Analogy Method (RAM)](./real-world-analogy-method.md) — translate technical problems into real-world analogies and transfer useful mechanisms back.
8. [Novelty-First Research (NFR)](./novelty-first-research.md) — identify research gaps before implementation.
9. [Cross-Domain Optimization (CDO)](./cross-domain-optimization.md) — transfer proven mechanisms from mature technologies.
10. [Life Sandbox Methodology (LSM)](./life-sandbox-methodology.md) — simulate life decisions before committing to them.
11. [Goal-First Methodology (GFM)](./goal-first-methodology.md) — define the desired outcome before acting.
12. [Iterative Improvement Methodology (IIM)](./iterative-improvement-methodology.md) — repeatedly analyze, improve and validate artifacts.
13. [Path Reconstruction Learning (PRL)](./path-reconstruction-learning.md) — reconstruct and reproduce the path behind existing work.
14. [Technology Repurposing Methodology (TRM)](./technology-repurposing-methodology.md) — discover new applications for existing technologies.
15. [Cleanup-First Methodology (CFM)](./cleanup-first-methodology.md) — remove unnecessary elements before improving a system.
16. [Universal Improvement Cycle (UIC)](./universal-improvement-cycle.md) — combine the other methodologies into a repeatable engineering and autonomous-agent workflow.
17. [Historical Optimization Methodology (HOM)](./historical-optimization-methodology.md) — recover optimization techniques from resource-constrained historical software.
18. [Methodology Discovery Methodology (MDM)](./methodology-discovery-methodology.md) — discover, evaluate and document reusable engineering principles automatically.
19. [Hardware-Driven Research Intelligence (HDRI)](./hardware-driven-research-intelligence.md) — infer research directions from public hardware procurement and architecture evidence.
20. [Tool-First Methodology (TFM)](./tool-first-methodology.md) — create reusable tools before executing large AI tasks to reduce unnecessary inference.

21. [Fundamental Mechanism Discovery (FMD)](./fundamental-mechanism-discovery.md) — discover new applications and combinations of fundamental mechanisms.

22. [Synchronization Methodology (SM)](./synchronization-methodology.md) — recognize events using predefined observable criteria without prescribing the path.
23. [Incubation-Driven Research (IDR)](./incubation-driven-research.md) — alternate focused research with disengagement to generate and test ideas.
24. [Sleep-Onset Insight (SOI)](./sleep-onset-insight.md) — natural sleep onset and independent verification of spontaneous ideas.
25. [Non-Verbal Thinking (NVT)](./non-verbal-thinking.md) — Represent the problem visually, simulate the path of a data item, identify transformations, translate the insight into a formal model and test it.
26. [Mental Laboratory (ML)](./mental-laboratory.md) — Define a mechanism, mentally simulate normal operation and changes, record predicted outcomes, build a minimal prototype and compare.
27. [Free Association Research (FAR)](./free-association-research.md) — Define a question, allow ordinary spontaneous associations during a break, identify structural analogies, formulate hypotheses and test them.
28. [Perspective Shift (PS)](./perspective-shift.md) — Describe the same system as a graph, flow, physical mechanism or resource allocation problem; preserve constraints, derive alternatives and benchmark.
29. [Contemplative Reflection (CR)](./contemplative-reflection.md) — Study documented contemplative traditions, formulate a question, use a brief ordinary quiet reflection if comfortable, treat arising ideas as personal thoughts, independently verify factual claims. Stop if distressing or disruptive.
30. [Experience Decoding Methodology (EDM)](./experience-decoding-methodology.md) — Define a question, retrieve relevant experiences, express each as an analogy, abstract causal relationships, formulate a transferable principle, test on a new problem. AI may help extract candidates from notes with permission.
31. [Existing Answer Methodology (EAM)](./existing-answer-methodology.md) — search for functionally equivalent mechanisms in technology, nature and life before invention.
32. [Attention-Driven Discovery (ADD)](./attention-driven-discovery.md) — direct attention toward a question and test relevant observations.
33. [Dual-Agent Iterative Refinement (DAIR)](./dual-agent-iterative-refinement.md) — separate executor and critic and measure the useful iteration count.
34. [Research-Driven Improvement (RDI)](./research-driven-improvement.md) — match explicit improvement goals to existing research and implementations.
35. [Multi-Criteria Improvement Methodology (MCIM)](./multi-criteria-improvement-methodology.md) — compare alternative improvements using a vector of benefits and trade-offs.
36. [Passive Outcome Methodology (POM)](./passive-outcome-methodology.md) — draft v0.1: assess cumulative incidental benefits and costs of activity.

37. [Seed-Driven Automation (SDA)](./seed-driven-automation.md) — infer, generalize and automate a demonstrated human workflow.
38. [Reverse Causal Forecasting (RCF)](./reverse-causal-forecasting.md) — core invention and systems architecture methodology: unravel outcomes into consumers, decisions and original needs; explore next applications and validate forward.
39. [Architecture-First Reuse (AFR-A)](./architecture-first-reuse.md) — search for a complete equivalent architecture before implementation, then reuse modules and investigate remaining gaps.
40. [Absolute Minimum Methodology (AMM)](./absolute-minimum-methodology.md) — choose the least effort that delivers an equivalent required outcome and stop when requirements are met.
41. [Reverse Novelty Discovery (RND)](./reverse-novelty-discovery.md) — reconstruct the mechanisms behind scientific contributions and test transferable discovery techniques. Includes frontier continuation through sequential chat history (FCC).

42. [New Product Creation (NPC)](./new-product-creation.md) — reuse open-source projects and recursively improve complete product archives with AI.

43. [Recursive Instruction Improvement (RII)](./recursive-instruction-improvement.md) — find mature reference instructions and recursively improve one instruction against measurable criteria.

44. [Recursive Algorithm Creation (RAC)](./recursive-algorithm-creation.md) — collect existing algorithms and recursively improve them through AI, correctness checks and benchmarks.

45. [Recursive AI Self-Improvement (RASI)](./recursive-ai-self-improvement.md) — convert completed tasks into reusable instructions, tools and improved algorithms with a specialized Algorithmator agent.

46. [Scientific Novelty Search (IRDNS)](./scientific-novelty-methodology.md) — iterative resource-driven discovery, 30 novelty operators and a complete automated R&D pipeline for Embedded AI and Efficient Vision.
47. [Novelty Algorithm](./novelty-algorithm.md) — create new possibilities by transforming, improving and combining existing resources.
48. [Methodology Generator](./methodology-generator.md) — recursively generate methodologies from existing methodologies; see the [agent prompt](./methodology-generator-prompt.md).

49. [Distributed Context Methodology (DCM)](./distributed-context-methodology.md) — partition large corpora into independent AI contexts and exchange evidence through questions.

50. [Abstraction Removal Methodology (ARM)](./abstraction-removal-methodology.md) — study a working reference, reveal its architecture and mechanisms, reproduce and adapt.
51. [Experience-First Intelligence (EFI)](./experience-first-intelligence.md) — turn verified experience into reusable intelligence.

52. [Freedom-First Income Methodology (FFIM)](./freedom-first-income-methodology.md) — Denis's personal experience: optimize income for freedom, stability and quality of life.

53. [Recursive Experience-Driven Intelligence (REDI)](./recursive-experience-driven-intelligence.md) — structure experience, retrieve knowledge, detect and correct errors, and improve the learning mechanism itself.

54. [Experience Extraction and Automation (EEA)](./experience-extraction-and-automation.md) — extract structured experience, errors, instructions and automation from conversations.
55. [Infinite Recursive Improvement (IRI)](./infinite-recursive-improvement.md) — escape plateaus, evolve alternative branches and improve the optimizer itself.
56. [Recursive System Engineering (RSE)](./recursive-system-engineering.md) — decompose, optimize, delegate and automate work recursively.

57. [Scientific Experience Extractor (SEE)](./scientific-experience-extractor.md) — extract and verify reusable research experience from scientific publications.
58. [Bidirectional Evolution Reconstruction (BER)](./bidirectional-evolution-reconstruction.md) — reconstruct past and intermediate steps and forecast alternative futures from any known point.

59. [Experience Definition Methodology (EDM-2)](./experience-definition-methodology.md) — define experience, its dimensions, evidence and successful and failed paths.
60. [Automatic Experience Mining (AEM-2)](./automatic-experience-mining.md) — extract, verify and index reusable experience from all available authorized ChatGPT conversations.
61. [Semantic Deabstraction Methodology (SDM)](./semantic-deabstraction-methodology.md) — normalize idioms and ambiguous expressions into context-aware semantic representations.
62. [Neural Computation Offloading (NCO)](./neural-computation-offloading.md) — delegate validated recurring neural operations to conventional algorithms and tools.

63. [Universe Deployment Methodology (UDM)](./universe-deployment-methodology.md) — philosophical thought experiment about experience, dreams and constructive activity; distinguish speculation from evidence.

64. [Research Continuation Through Constraint Removal (RCCR)](./research-continuation-constraint-removal.md) — identify unresolved research blocked by documented constraints and resume it using available modern resources.
65. [Reality-to-Architecture Methodology (RAM-A)](./reality-to-architecture-methodology.md) — compose architectures from functional real-world analogies.
66. [Research-First Development (RFD)](./research-first-development.md) — overarching research and development workflow with method selection and transition criteria.
67. [Knowledge Frontier Methodology (KFM)](./knowledge-frontier-methodology.md) — reconstruct collective experience and test hypotheses at the unresolved frontier.
68. [Experience-Driven Continuation (EDC 80/20)](./experience-driven-continuation.md) — continue a human-created corpus with separate human and AI instructions.

### Where to start

- Discovering new methodologies: MDM searches sources, extracts principles and proposes additions to the collection for review.

- Improving existing software: UIC coordinates CFM (cleanup), BDO (profiling), RUR (reuse), IIM (iteration) and AEM (automation).
- Building a new system: GFM → RFR → RUR → AFR → AEM; use PFD when the path repeatedly fails.
- Research and learning: NFR identifies gaps; PRL reconstructs existing work; CDO and RAM seek alternative mechanisms; TRM finds new uses for existing technologies; HOM studies historical resource-constrained software.
- Planning decisions: GFM defines the outcome; LSM compares scenarios before action.

English and Russian versions are included.

## Репозиторий методологий

Практические принципы, сформированные за год инженерной и исследовательской работы Дениса Коновалова. На первый взгляд они просты, но понимание их практической ценности потребовало времени.

1. [Result-First Research (RFR)](./result-first-research.md) — сначала реализовать конечный результат, затем оптимизировать.
2. [Path-First Diagnosis (PFD)](./path-first-diagnosis.md) — если ничего не получается, сначала проверить правильность выбранного пути.
3. [Reuse-First Research (RUR)](./reuse-first-research.md) — прежде чем разрабатывать самостоятельно, найти и оценить готовые решения.
4. [Action-First Research (AFR)](./action-first-research.md) — не думай, а делай: продумай несколько шагов, действуй и проверяй результат.
5. [Adaptive Engineering Methodology (AEM)](./adaptive-engineering-methodology.md) — найди готовое, адаптируй, создай, оптимизируй и автоматизируй.
6. [Bottleneck-Driven Optimization (BDO)](./bottleneck-driven-optimization.md) — разбери архитектуру, найди узкие места и оптимизируй вычисления.
7. [Real-World Analogy Method (RAM)](./real-world-analogy-method.md) — всё и так есть в реальной жизни: перенеси задачу в физический мир и верни найденное решение обратно.
8. [Novelty-First Research (NFR)](./novelty-first-research.md) — сначала найди границу научных знаний.
9. [Cross-Domain Optimization (CDO)](./cross-domain-optimization.md) — переноси оптимизации из других технологических областей.
10. [Life Sandbox Methodology (LSM)](./life-sandbox-methodology.md) — создай тестовый контур жизни и проверяй сценарии заранее.
11. [Goal-First Methodology (GFM)](./goal-first-methodology.md) — сначала поставь цель, затем действуй.
12. [Iterative Improvement Methodology (IIM)](./iterative-improvement-methodology.md) — анализируй, улучшай, проверяй и повторяй.
13. [Path Reconstruction Learning (PRL)](./path-reconstruction-learning.md) — восстанови причинно-следственные связи и самостоятельно пройди путь автора.
14. [Technology Repurposing Methodology (TRM)](./technology-repurposing-methodology.md) — ищи новые задачи для готовых технологий.
15. [Cleanup-First Methodology (CFM)](./cleanup-first-methodology.md) — сначала убери лишнее, затем улучшай оставшееся.
16. [Universal Improvement Cycle (UIC)](./universal-improvement-cycle.md) — объединяет остальные методологии в повторяемый цикл улучшения для инженера и автономного ИИ-агента.
17. [Historical Optimization Methodology (HOM)](./historical-optimization-methodology.md) — изучай оптимизации старых программ и переноси их в современные системы.
18. [Methodology Discovery Methodology (MDM)](./methodology-discovery-methodology.md) — автоматизируй поиск, оценку и создание новых инженерных методологий.
19. [Hardware-Driven Research Intelligence (HDRI)](./hardware-driven-research-intelligence.md) — исследуй перспективные направления по публичным данным о закупках и архитектуре оборудования.
20. [Tool-First Methodology (TFM)](./tool-first-methodology.md) — сначала создай инструменты для масштабной задачи, затем выполняй её с минимумом лишних вычислений ИИ.

21. [Fundamental Mechanism Discovery (FMD)](./fundamental-mechanism-discovery.md) — исследуй фундаментальные механизмы, их комбинации и новые практические применения.

22. [Synchronization Methodology (SM)](./synchronization-methodology.md) — распознавай события по заранее определённым признакам, не задавая путь их наступления.
23. [Incubation-Driven Research (IDR)](./incubation-driven-research.md) — чередуй активное исследование с отдыхом для генерации и проверки идей.
24. [Sleep-Onset Insight (SOI)](./sleep-onset-insight.md) — естественное засыпание и проверка спонтанных идей.
25. [Non-Verbal Thinking (NVT)](./non-verbal-thinking.md) — Мышление без слов.
26. [Mental Laboratory (ML)](./mental-laboratory.md) — Мысленная лаборатория.
27. [Free Association Research (FAR)](./free-association-research.md) — Свободные ассоциации.
28. [Perspective Shift (PS)](./perspective-shift.md) — Смена представления задачи.
29. [Contemplative Reflection (CR)](./contemplative-reflection.md) — Созерцательное размышление.
30. [Experience Decoding Methodology (EDM)](./experience-decoding-methodology.md) — Извлечение принципов из жизненного опыта.
31. [Existing Answer Methodology (EAM)](./existing-answer-methodology.md) — ищи существующие функциональные аналоги в технологиях, природе и жизни до изобретения.
32. [Attention-Driven Discovery (ADD)](./attention-driven-discovery.md) — направляй внимание на вопрос и проверяй полезные наблюдения.
33. [Dual-Agent Iterative Refinement (DAIR)](./dual-agent-iterative-refinement.md) — разделяй исполнителя и критика, измеряй полезное число итераций.
34. [Research-Driven Improvement (RDI)](./research-driven-improvement.md) — сопоставляй цели улучшения с готовыми исследованиями и реализациями.
35. [Multi-Criteria Improvement Methodology (MCIM)](./multi-criteria-improvement-methodology.md) — сравнивай альтернативы по вектору улучшений и потерь.
36. [Passive Outcome Methodology (POM)](./passive-outcome-methodology.md) — черновик v0.1: оценивай накопительную пассивную пользу и потери деятельности.

37. [Seed-Driven Automation (SDA)](./seed-driven-automation.md) — извлекай намерение и автоматизируй действия по зерну человеческого опыта.
38. [Reverse Causal Forecasting (RCF)](./reverse-causal-forecasting.md) — методология архитектора-изобретателя: распутывай результат до потребителя, решения и исходной потребности; ищи новые применения и проверяй в прямом направлении.
39. [Architecture-First Reuse (AFR-A)](./architecture-first-reuse.md) — прежде чем писать большой проект, найди полный аналог архитектуры, затем готовые модули и исследуй оставшиеся пробелы.
40. [Absolute Minimum Methodology (AMM)](./absolute-minimum-methodology.md) — делай абсолютный минимум: получай эквивалентный результат с минимальными усилиями и останавливайся при выполнении требований.
41. [Reverse Novelty Discovery (RND)](./reverse-novelty-discovery.md) — распутывай научную новизну до техники её получения и проверяй перенос на новые задачи. Продолжение исследования через последовательную историю чата (FCC).

42. [Создание нового продукта (NPC)](./new-product-creation.md) — найди готовые открытые решения, передай их ИИ и рекурсивно улучшай архивы полученных продуктов.

43. [Инструкция улучшения одной инструкции (RII)](./recursive-instruction-improvement.md) — найди похожие инструкции и наиболее зрелый эталон, затем рекурсивно улучшай одну инструкцию по заданным критериям.

44. [Инструкция создания алгоритмов (RAC)](./recursive-algorithm-creation.md) — собери существующие алгоритмы в архив, передай ИИ и рекурсивно улучшай полученные алгоритмы.

45. [Методология улучшения ИИ (RASI)](./recursive-ai-self-improvement.md) — после каждого запроса создавай или улучшай инструкции, автоматизируй их инструментами и передавай алгоритмы Алгоритматору.

46. [Поиск научной новизны (IRDNS)](./scientific-novelty-methodology.md) — рекурсивно исследуй возможности ресурсов, применяй 30 операторов новизны и автоматизируй исследования Embedded AI и Efficient Vision.
47. [Алгоритм новизны](./novelty-algorithm.md) — создавай новое из старого посредством преобразования, улучшения, соединения и синергии.
48. [Генератор методологий](./methodology-generator.md) — рекурсивно создавай методологии из методологий; [готовый промпт](./methodology-generator-prompt.md).

49. [Методология распределённого контекста (DCM)](./distributed-context-methodology.md) — разделяй документы между мини-ИИ и объединяй знания через обмен вопросами и свидетельствами.

50. [Методология снятия абстракций (ARM)](./abstraction-removal-methodology.md) — изучи готовый объект, раскрой архитектуру и механизмы, воспроизведи и адаптируй.
51. [Интеллект через опыт (EFI)](./experience-first-intelligence.md) — преобразуй проверенный опыт в повторно используемые способности.

52. [Методология заработка денег — личный опыт Дениса (FFIM)](./freedom-first-income-methodology.md) — стабильный доход, свобода, минимальный стресс и финансовый риск.

53. [Recursive Experience-Driven Intelligence (REDI)](./recursive-experience-driven-intelligence.md) — грамотно накапливай опыт, формулируй и находи знания, обнаруживай и исправляй ошибки, улучшай сам механизм обучения.

54. [Experience Extraction and Automation (EEA)](./experience-extraction-and-automation.md) — извлечение опыта из переписок, ошибок, инструкций и автоматизации.
55. [Infinite Recursive Improvement (IRI)](./infinite-recursive-improvement.md) — бесконечное рекурсивное улучшение, выход из плато и улучшение улучшателя.
56. [Recursive System Engineering (RSE)](./recursive-system-engineering.md) — системное проектирование, декомпозиция, оптимизация и автоматизация.

57. [Scientific Experience Extractor (SEE)](./scientific-experience-extractor.md) — извлечение и проверка чужого научного опыта из статей ВАК и диссертаций.
58. [Bidirectional Evolution Reconstruction (BER)](./bidirectional-evolution-reconstruction.md) — двунаправленная реконструкция развития, восстановление промежуточных шагов и прогнозирование будущего.

59. [Experience Definition Methodology (EDM-2)](./experience-definition-methodology.md) — определение опыта, его составляющих, доказательств, успешных и неудачных путей.
60. [Automatic Experience Mining (AEM-2)](./automatic-experience-mining.md) — автоматическое извлечение и проверка опыта из всех доступных чатов ChatGPT.
61. [Semantic Deabstraction Methodology (SDM)](./semantic-deabstraction-methodology.md) — семантическое снятие абстракций, преобразование фразеологизмов и метафор в формализованный смысл.
62. [Neural Computation Offloading (NCO)](./neural-computation-offloading.md) — делегирование повторяемых нейронных вычислений обычным алгоритмам и инструментам.

63. [Universe Deployment Methodology (UDM)](./universe-deployment-methodology.md) — философский мысленный эксперимент об опыте, сновидениях и созидании с разделением гипотез и научных данных.

64. [Продолжение исследований через устранение ограничений (RCCR)](./research-continuation-constraint-removal.md) — находи незавершённые научные работы, выявляй причину остановки и проверяй возможность её устранения современными инструментами.
65. [Reality-to-Architecture Methodology (RAM-A)](./reality-to-architecture-methodology.md) — проектирование архитектур через функциональные аналогии реального мира.
66. [Research-First Development (RFD)](./research-first-development.md) — главная методология: исследование → разработка, выбор методов и критерии перехода.
67. [Knowledge Frontier Methodology (KFM)](./knowledge-frontier-methodology.md) — восстанови коллективный опыт и исследуй точку остановки научных знаний.
68. [Experience-Driven Continuation (EDC 80/20)](./experience-driven-continuation.md) — продолжение базы человеческого опыта с отдельными инструкциями человеку и ИИ.

### С чего начать

- Создание новых методологий: MDM ищет источники, извлекает принципы и предлагает дополнения сборника для проверки.

- Улучшение готовой программы: UIC объединяет CFM (чистка), BDO (профилирование), RUR (поиск готового), IIM (итерации) и AEM (автоматизация).
- Создание новой системы: GFM → RFR → RUR → AFR → AEM; при повторных неудачах используй PFD.
- Исследования и обучение: NFR ищет научные пробелы, PRL восстанавливает путь автора, CDO и RAM ищут альтернативные механизмы, TRM — новые применения технологий, HOM — исторические способы оптимизации.
- Планирование решений: GFM определяет цель, LSM сравнивает сценарии до начала действий.

## Autonomous task resolution and automation / Автономное решение задач и автоматизация

- [Life Signal Interpretation (LSI) / Интерпретация жизненного опыта](./life-signal-interpretation-methodology.md) — extract useful mechanisms from everyday observations and test their transfer to current tasks.
- [Maximum Automation Methodology (MAM) / Максимальная автоматизация](./maximum-automation-methodology.md) — eliminate unnecessary work, delegate, reuse tools, automate execution and verification, and reduce human effort iteratively.
- [Autonomous Task Resolution (ATR) / Автономное решение задач](./autonomous-task-resolution.md) — analyze conversation, recover context, select or synthesize tools, delegate to agents, execute, verify, and improve the process with minimal necessary interlocutor involvement.

## Emotion-Driven Discovery (EDD) / Открытия через эмоциональный отклик

- [Новая методология EDD](./emotion-driven-discovery.md) — эмоции как возможная внутренняя телеметрия значимости информации, инструкция человеку, научные источники, журнал наблюдений, экспериментальный протокол и вычислительный аналог для AGI.
- Связь с [жизненными сигналами (LSI)](./life-signal-interpretation-methodology.md), [направленным вниманием (ADD)](./attention-driven-discovery.md) и [синхронизацией (SM)](./synchronization-methodology.md).
- **Эмоция определяет, что исследовать; эксперимент — чему верить.** Эффективность и научная новизна требуют проверки.


## Recommendations / Рекомендации

[Каталог предложенных методологий и проектов / Proposed methodologies and projects](./recommendations/README.md) — candidates for review, not approved methods.
