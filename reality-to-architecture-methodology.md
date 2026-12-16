# Reality-to-Architecture Methodology (RAM-A)
Author: Denis Konovalov
Version: 1.0 — hypothesis

## English
Search real-world systems for functional solutions before inventing architecture. Define the desired function, remove domain-specific labels, search nature, physics, organizations and mature engineering, map roles and interactions, identify where analogies fail, search existing implementations, prototype the simplest candidate and benchmark. Example: piano keys suggest specialist activation, an orchestra suggests coordination, a company suggests distributed experience, a dispatcher suggests routing. Related RAM and CDO; this method focuses on composing architecture from multiple analogies. Historical precedents: Marvin Minsky, The Society of Mind (1986); Herbert Simon, The Architecture of Complexity (1962), DOI 10.2307/985254; Edwin Hutchins, Cognition in the Wild (1995); Dorigo et al., Ant System (1996), DOI 10.1109/3477.484436. These are related approaches, not identical phone architectures. Nature is a source of hypotheses, not proof that every solution exists there.

## Русский
Ищи функциональные решения в реальном мире до проектирования архитектуры. Определи функцию, сними предметную абстракцию, найди аналогии в природе, физике, организациях и инженерии, сопоставь роли и взаимодействия, выяви границы аналогий, найди готовые реализации, собери минимальный прототип и проверь метриками. Пример: клавиши пианино — активация специалиста; оркестр — координация; компания — распределение опыта; диспетчер — маршрутизация. В отличие от RAM и CDO здесь акцент на сборке архитектуры из нескольких аналогий. Научные предшественники: Минский — общество разума; Саймон — иерархические почти декомпозируемые системы; Хатчинс — распределённое познание; Дориго — муравьиные алгоритмы. Это близкие принципы, не идентичные архитектуры телефонов. Реальный мир — источник гипотез, а не доказательство существования всех ответов. Проверка: сравнить проектирование с аналогиями и без них при равном бюджете по качеству, времени и реализуемости.


## Пошаговый учебный пример (иллюстративный)

1. Нужно распределить задачи между мини-ИИ.
2. Вспомнить оркестр и диспетчерскую.
3. Выделить специалистов и координатора.
4. Сопоставить роли с моделями и реестром навыков.
5. Проверить готовые реализации.
6. Собрать прототип с двумя исполнителями и сравнить.

Это сценарий применения, а не отчёт о выполненном эксперименте.


## v1.1 — Feedback-driven representation ladder (candidate)
If a technically correct diagram is not understood, do not merely add graphics or animation. Identify the operation the reader must predict; map actors, objects and actions to a familiar physical system; simulate one item; map back to exact contracts and identify where the analogy breaks. Example: fixed-function specialist, librarian, desk and archive → LLM1, context manager, bounded working memory and external storage. The librarian changes the desk, not the specialist's weights or identity. Compare component diagram, trace and analogy on unseen scenarios using next actor/action/source prediction, time and correction count. Preserve correctness, permissions and uncertainty. Evidence: [qualitative dialogue audit](https://github.com/denis-linux/research/blob/main/studies/agi-functional-context-switching/README.md); no independent comprehension test yet.


## v1.2 — Explanation as a diagnostic instrument (candidate)
When a reader cannot predict the next actor/action/output, identify the first ambiguous transition. Distinguish presentation failure, missing evidence and missing system contract. Counterfactually remove a component, enumerate unowned required postconditions, find a real-world functional donor, map back to exact interfaces and compare with simple replacement. Test on complete and deliberately incomplete diagrams; count true missing contracts and false positives. Do not equate reader confusion with architectural defect.
[Qualitative evidence and tests](https://github.com/denis-linux/research/blob/main/studies/agi-functional-context-switching/hidden-mechanisms.md). Independent efficacy validation pending.
