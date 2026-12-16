# Experience Decoding Methodology (EDM)

**Author / Автор сборника:** Denis Konovalov
**Version:** 1.0

## English

Define a question, retrieve relevant experiences, express each as an analogy, abstract causal relationships, formulate a transferable principle, test on a new problem. AI may help extract candidates from notes with permission.

## Русская версия — Извлечение принципов из жизненного опыта

Сформулируй вопрос, вспомни связанные ситуации, вырази их аналогиями, выдели причинно-следственные связи, сформулируй переносимый принцип и проверь на новой задаче. ИИ может извлекать кандидатов из заметок с разрешения автора.

## Foundations, hypotheses and limitations / Источники, гипотезы и ограничения

Author's truck/pizza analogy: high capacity does not imply low latency for a small task. Match workload to resources; test throughput and latency separately. The idea that answers are already given is a metaphor for extracting knowledge from experience, not a verified external message. Hypothesis: systematic abstraction of prior experience yields useful testable principles.

These are proposed practical adaptations, not claims of original discovery or independently validated protocols. / Это предлагаемые практические адаптации, а не утверждения о научном приоритете или независимо подтверждённые протоколы. Возникшие идеи проверяются экспериментально; субъективные ощущения не доказывают внешнего источника информации.


## Пошаговый учебный пример (иллюстративный)

1. Аналогия КамАЗ и доставка пиццы.
2. Выделить различие грузоподъёмности и задержки.
3. Перенести на CPU и GPU.
4. Предположить преимущество CPU на малых операциях.
5. Измерить задержку и throughput отдельно.

Это сценарий применения, а не отчёт о выполненном эксперименте.


## Evidence-level separation and inverse ambiguity / Разделение доказательств и неоднозначность реконструкции

Refinement candidate, 2026-12-17. [Research audit](https://github.com/denis-linux/research/blob/main/studies/agi-methodology-evolution-2026-12-17/README.md).
1. Record each episode's source type: original, summary, tool receipt, runtime log, reconstructed fixture, or inference. Explicitly mark inaccessible spans.
2. Separate artifact persistence, executable behavior and transfer to independent tasks. A Git readback does not validate scientific claims; a reconstructed example does not prove a historical run.
3. For before/after or narrative evidence retain multiple possible mechanisms. Select a minimal discriminating observation; replay candidates and test transfer. Do not equate plausibility with historical fact.
4. Convert corrective feedback into a narrow acceptance test and run it against the affected deliverable and a different case. Record the negative result and avoid duplicating unchanged experience.
5. Publish only authorized sanitized data, verify destination and index, preserve checkpoint and evidence gaps.
Example: the reported 2/4→4/4 routing result was recomputed on the fixed synthetic fixture using equivalent JS; hardcoded negation fails on “not memory”. The original Python execution and generalization are not established. Independent validation of this methodology refinement pending. Compare against previous EDM on held-out audits for false claims, transfer, omissions and human effort.
