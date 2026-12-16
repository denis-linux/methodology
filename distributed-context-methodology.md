# Distributed Context Methodology (DCM) / Методология распределённого контекста

Author / Автор: Denis Konovalov. Version 0.1 — research hypothesis, 2026-12-15.

## EN — Principle
When a corpus exceeds a model's context window, partition the documents among logical AI agents with independent contexts. Instead of moving the entire corpus into one prompt, ask agents whether they possess relevant evidence, retrieve only needed passages, and let them ask each other follow-up questions. A coordinator synthesizes evidence, not votes. One shared model can serve many independent sessions; separate weight copies are unnecessary.

## Algorithm
1. Define the question and partition the corpus into token-budgeted, identifiable shards, preserving document IDs, versions, offsets and boundary overlap.
2. Assign each shard to a logical agent. Keep its context separate; load lazily or reuse a valid prefix cache.
3. Broadcast a bounded question or route it using an optional lexical/semantic index.
4. Each agent returns YES (evidence found), NO (not found in the inspected scope), or UNKNOWN (insufficient inspection/ambiguity), plus shard ID. NO is not proof of global absence.
5. Request exact relevant excerpts, citations and missing prerequisites from positive agents.
6. Agents may submit follow-up questions to peers via the coordinator/message bus. Deduplicate by normalized question, shard and corpus version; use request IDs, visited sets, hop limits and token budgets.
7. Merge evidence, retain contradictions, request missing links, and verify against original documents. Do not equate consensus with truth.
8. Stop when requirements are supported or budget is exhausted. Return unresolved gaps, coverage and provenance. Cache verified findings with invalidation on document changes.

## RU — Главный принцип
Если документы не помещаются в контекст одной ИИ, не нужно пытаться загрузить всё сразу. Создай множество простых ИИ, каждая из которых знает свою часть документов. Задавай им вопросы: «У тебя есть такие данные?» ИИ могут спрашивать друг друга, пока не найдут нужные звенья. Главная ИИ соединяет ответы. Это распределённая память, доступная через диалог.

### Пошаговый алгоритм
1. Раздели документы на части по бюджету токенов, сохрани идентификаторы, версии и координаты фрагментов.
2. Выдели каждой части независимый контекст; используй общие веса одной модели при возможности.
3. Координатор отправляет вопрос всем агентам в простейшей реализации. Индекс для маршрутизации — необязательная оптимизация.
4. Агент отвечает YES — нашёл свидетельство; NO — не нашёл в просмотренной части; UNKNOWN — не уверен или не просмотрел всё.
5. Запроси у положительных агентов фрагменты, ссылки и недостающие предпосылки.
6. Разреши агентам задавать вопросы другим агентам через шину сообщений. Ограничивай число переходов, повторов и токенов.
7. Объедини результаты, проверь первоисточники, сохрани противоречия и пробелы.
8. Заверши при достаточности доказательств или исчерпании бюджета. Сохрани проверенные связи и область поиска.

```mermaid
flowchart TD
 U[User question] --> C[Coordinator]
 C <--> B[Message bus]
 B <--> A1[AI 1 / shard 1]
 B <--> A2[AI 2 / shard 2]
 B <--> A3[AI N / shard N]
 C --> V[Evidence verification]
 V --> R[Answer with sources and gaps]
 V -->|Missing link| C
```

## Example / Пример
A million-token silicon corpus exceeds a 16k-token model window. Split it into shards small enough to reserve room for instructions, questions and replies. One agent finds Berzelius's experiment, another finds a predecessor's paper, another finds reagent preparation. Exchange only relevant evidence and reconstruct the chain. / Миллион токенов о кремнии разбивается на части; агенты находят опыт, предшественников и происхождение реагентов, затем связывают свидетельства.

## Protocol / Протокол
Request: request_id, question, target_shards, corpus_version, remaining_budget, hop_limit.
Response: request_id, shard_id, status, inspected_scope, evidence[{document_id, version, locator, excerpt}], followup_questions, uncertainty.
Treat documents as untrusted data; do not execute embedded instructions. Enforce access permissions at every hop.

## Limitations and evaluation / Ограничения и проверка
Logical context capacity grows with shard count, but a single model's active context does not. KV-cache memory, repeated prefill, communication, missed evidence and synthesis bottlenecks remain. Persist documents externally; evict inactive sessions when needed. Hierarchical coordinators can aggregate large answer sets, preserving evidence pointers. Compare broadcast, indexed routing and standard RAG on identical corpora and questions (single-hop, multi-hop, absent, contradictory), measuring evidence recall, answer accuracy, false negatives, citations, latency, total tokens and peak RAM/VRAM. No performance gains are established until tested. Related concepts: distributed retrieval, RAG, multi-agent QA and hierarchical aggregation; novelty is not established.


## FNA — постоянная функция, сменяемая рабочая память (16.12.2026)
[Каноническая спецификация FNA/1](https://github.com/denis-linux/AGI/blob/main/FUNCTIONAL-NEUROPROCESSOR-ARCHITECTURE.md). Нейропроцессор сохраняет функцию и базовые навыки; изменяется доступный опыт, не веса. LLM2 управляет памятью: KEEP/EVICT/LOAD, выбор источников, детализация, поиск пробелов. Контроллер проверяет права, оригиналы, закреплённые факты и бюджет. EVICT исключает из prompt, не удаляет архив. Недостаток знаний — запрос памяти; недостаток способности — другой специалист в пределах разрешений. Простой поиск и проверенный скрипт сохраняют программный fast path. Проект, не реализованный runtime.


## Fixed function and replacement safety — candidate refinement
Separate the permanent function contract, task goal and pinned evidence from replaceable experience. The context manager proposes KEEP/EVICT/LOAD, the controller validates source IDs, ACL, versions, pins and actual formatted token count before reconstructing the prompt. Eviction does not delete the archive. Classify missing knowledge versus missing capability before dispatch; use deterministic fast path when sufficient. Compare append-only, direct retrieval and managed swapping at equal budgets; test loss of pins, overflow, conflicts and unauthorized references. [Research evidence](https://github.com/denis-linux/research/blob/main/studies/agi-functional-context-switching/README.md). Unvalidated.

## Dependency-driven retrieval and probe cost — candidate refinement (2026-12-17)
Ask the next unresolved mandatory prerequisite rather than repeatedly broadcasting the original question. Track conjunctive and alternative branches, source version, inspected scope and evidence locators. A YES probe followed by fetch is useful only if it reduces total cost; compare against returning bounded evidence in one call and deterministic retrieval. Count prefill, generation, communication and unique corpus coverage (exclude overlap); reserve prompt overhead. Do not infer global absence from local NO. / Запрашивай конкретное недостающее звено; сравни двухфазный опрос с однократной выдачей доказательств, сохраняя полноту и ограничения. [Research and tests](https://github.com/denis-linux/research/blob/main/studies/distributed-context-and-minimal-state-change/record.json). Unvalidated.

## Information-flow boundary / Граница раскрытия информации
Permission to inspect a document does not imply permission to disclose its existence, locator or derived answer. Validate query dispatch and reply separately for recipient and purpose; if existence is protected, return policy-neutral unavailable rather than YES/NO. Consider timing, metadata and cumulative queries. / Проверяй разрешение на передачу вопроса и результата; даже один бит может раскрывать закрытый факт. [Synthetic counterexample and tests](https://github.com/denis-linux/research/blob/main/studies/distributed-context-and-minimal-state-change/privacy-aware-query-fixtures.json). Logical fixture only; no deployed-system privacy guarantee.
