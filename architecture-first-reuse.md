# Architecture-First Reuse (AFR-A)

**Author:** Denis Konovalov  
**Version:** 1.0

## English

**Warning: read this before writing a large project.**

Assume you may be reinventing the wheel, even when an idea feels entirely original. Search for a complete existing architecture before writing implementation code, not merely for individual components.

1. Define the goal and describe the complete architecture, modules, interfaces, data flows and intended behavior.
2. Ask AI to search for functionally equivalent complete projects across GitHub, papers, dissertations and other sources, using alternative terminology.
3. Compare actual implementations, documentation, tests, maturity, licenses and constraints against the architecture.
4. If a suitable complete solution exists, reuse or adapt it.
5. Otherwise map ready-made modules and their possible combinations into the architecture; verify compatibility.
6. Identify remaining gaps and implement only what is needed.
7. Investigate scientific novelty through unresolved limitations, unexplored interactions and testable hypotheses. Failure to find an equivalent is not proof of novelty.

Reported motivating example: the author spent a night designing and implementing a project believed original, then asked AI to find equivalents and discovered a reportedly matching, more mature project. This account is not independently verified. Subjective inspiration does not establish originality or an external source of ideas.

Distinction from RUR: search for the entire system first. Distinction from RDI: prevent redundant initial development rather than only improve an existing baseline. Use NFR for novelty and RCF to reconstruct needs and dependencies.

Test the method by comparing duplicate implementation effort, search cost, time to working solution and quality against component-first search. Time-box search; verify actual equivalence rather than trusting AI summaries.

## Русский

**Внимание! Прежде чем писать большой проект, прочти это.**

Исходи из предположения, что ты заново изобретаешь велосипед. Даже если идея кажется абсолютно оригинальной, кто-то мог уже реализовать её целиком и продвинуться дальше. Не начинай масштабную реализацию до поиска полного аналога.

1. Опиши конечную цель, полную архитектуру, модули, интерфейсы, потоки данных и принцип работы.
2. Попроси ИИ найти полностью готовые функциональные аналоги на GitHub, в статьях, диссертациях и других источниках. Используй альтернативные термины и описания механизмов.
3. Сравни реальные реализации, документацию, тесты, зрелость, лицензии и ограничения.
4. Если подходящий полный аналог существует, используй или адаптируй его.
5. Если нет, сопоставь сетку готовых модулей с архитектурой, исследуй их комбинации и проверь совместимость.
6. Выдели недостающие элементы и реализуй только необходимое.
7. Ищи научную новизну в нерешённых ограничениях, неисследованных взаимодействиях и проверяемых гипотезах. Отсутствие найденного аналога не доказывает новизну.

### Практический пример автора

Автор сообщает, что всю ночь разрабатывал проект, считая его оригинальным. После реализации поиск с помощью ИИ обнаружил, по его оценке, совпадающий и более завершённый проект. Это пример возможного независимого повторного изобретения; совпадение не проверено независимо. Ощущение озарения не доказывает оригинальность или внешний источник мыслей.

### Связь с другими методологиями

RUR — поиск готовых решений; AFR-A требует сначала искать архитектуру целиком. RDI — улучшение существующего проекта; AFR-A предотвращает лишнюю первоначальную разработку. NFR — поиск научной новизны. RCF — восстановление исходных потребностей и связей.

### Проверка

Сравни поиск полной архитектуры с поиском отдельных компонентов по времени, затратам поиска, объёму повторной разработки и качеству результата. Ограничивай бюджет поиска, проверяй эквивалентность самостоятельно. Методология предложена, эффективность требует экспериментальной проверки.

**Сначала найди готовое целиком. Затем найди готовые части. Создавай только недостающее.**
