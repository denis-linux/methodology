# Architecture-First Reuse (AFR-A)

**Author:** Denis Konovalov  
**Version:** 2.0 — proposed, 16.12.2026

## English

**Warning: architecture first, research second, implementation last. Applies to any product, not just large projects.**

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

**Внимание! Сначала архитектура, потом исследования, потом разработка. Применяется к любому продукту, программе, устройству или нейросети.**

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


## V2 — обязательный порядок / Mandatory sequence

**Не пиши продукт сразу. Сначала продумай, как он работает, затем попроси ИИ найти исследования и готовые реализации именно такой архитектуры. Создавай только недостающее.**

Родители: [Methodology Generator](methodology-generator.md), [MDM](methodology-discovery-methodology.md), [RII](recursive-instruction-improvement.md), [SDMR](source-driven-methodology-refinement.md), [UAE](universal-architecture-explanation.md), [RUR](reuse-first-research.md), [RDI](research-driven-improvement.md). Оператор: углубление существующей AFR-A, а не новый смысловой дубликат.

### Исполнимый алгоритм

| Шаг | Вход | Действие | Наблюдаемый выход / условие перехода |
|---|---|---|---|
| 1 | Идея | Опиши конечный результат, пользователя, вход и выход | Цель и критерии приёмки |
| 2 | Цель | Нарисуй предварительную функциональную архитектуру V0: блоки, связи, потоки данных и управления | Схема и перечень блоков |
| 3 | V0 | Для каждого блока опиши функцию, вход, операцию, выход, зависимость и причину существования; пройди один запрос от начала до конца, включая ошибку | Пошаговый сценарий и интерфейсы; неизвестное пометь вопросом |
| 4 | V0 и вопросы | Передай ИИ всю архитектуру; ищи сначала функциональный аналог всей системы, в том числе под другими названиями | Журнал запросов, ссылки, таблица аналогов |
| 5 | Аналоги | Прочитай доступные первоисточники, статьи, диссертации, документацию и код; проверь, действительно ли совпадает механизм | Матрица блок/источник/результат/ограничение/лицензия |
| 6 | Пробелы | Для каждого непокрытого блока ищи исследования, готовые библиотеки и алгоритмы; изучи отрицательные результаты и ограничения | Карта покрытия и варианты интеграции |
| 7 | Доказательства | Сравни варианты по качеству, скорости, памяти, стоимости, совместимости, безопасности и трудозатратам; пересмотри V0 | Архитектура V1 и обоснование выбора |
| 8 | V1 | Если есть подходящая полная система — адаптируй; если есть части — интегрируй; если нет — реализуй только обоснованные пробелы | Минимальная рабочая система |
| 9 | Система | Проверь критерии приёмки, ошибки и совместимость; при неудаче вернись к шагу 3, 5 или 7 | Результаты испытаний, обновлённая архитектура, сохранённый опыт |

До V1 не начинать масштабное написание кода. Разрешены ограниченные прототипы для проверки спорного механизма. V0 — функциональная гипотеза, не окончательное техническое решение. Не надо придумывать внутреннюю реализацию каждого блока до поиска. При недостатке сведений или доступа обозначь пробелы; при исчерпании бюджета остановись с журналом и следующим шагом. Не считай отсутствие найденного аналога доказательством новизны. Если готовый продукт не подходит, укажи конкретную причину.

```mermaid
flowchart TD
 A[Идея и цель] --> B[Архитектура V0: функции и потоки]
 B --> C[Пошаговое описание работы]
 C --> D[Поиск целых архитектур и исследований]
 D --> E{Подходящий полный аналог?}
 E -->|Да| F[Адаптация]
 E -->|Нет| G[Поиск готовых блоков и научных решений]
 G --> H[Матрица покрытия и пробелов]
 F --> I[Архитектура V1]
 H --> I
 I --> J[Интеграция и реализация только недостающего]
 J --> K{Приёмочные испытания}
 K -->|Неудача| B
 K -->|Успех| L[Рабочий продукт и сохранённый опыт]
```

### Учебный пример: минимальная нейросеть для инструментов

Иллюстративный сценарий, не отчёт о проведённом эксперименте.
1. Цель: локальный ИИ принимает запрос «проверь память» и вызывает подходящий инструмент.
2. V0: текст → токенизация → минимальная модель обработки контекста → выбор инструмента → выполнение → ответ.
3. Вопрос: нужен ли FFN для выбора инструмента? Гипотеза: достаточно внимания с внешней памятью; это не установленный факт.
4. ИИ ищет целые tool-calling архитектуры и исследования attention-only transformers, удаления FFN, маршрутизации и внешней памяти.
5. Сопоставляет источники с блоками V0; проверяет, какие решения доступны и какие показатели измерены. Если attention-only не справляется, сохраняет FFN либо исследует альтернативу.
6. V1 выбирает подходящую проверенную модель и инструменты; пишет только отсутствующий интерфейс или механизм.
7. Сравнивает с исходной моделью на одинаковых запросах: точность выбора инструмента, задержка, RAM, ошибки и доля успешных действий. Никакого обещанного ускорения без измерения.

Контрпример: критическое устройство с уникальными условиями может не иметь готового допустимого аналога; тогда поиск ограничивается бюджетом, а разработка и независимая валидация необходимы. Нельзя использовать неподходящий код ради повторного использования.

### Готовая инструкция для ИИ

> Не начинай реализацию. Сначала сформулируй конечную цель и функциональную архитектуру V0: блоки, функции, входы, выходы, связи, последовательность действий и критерии результата. Затем используй эту архитектуру как поисковое задание: найди научные статьи, диссертации, существующие целые системы и код, включая функциональные аналоги под другими названиями. Проверь первоисточники, составь матрицу покрытия и выяви реальные пробелы. Предложи архитектуру V1 с обоснованными альтернативами. Используй готовое целиком, затем готовые части, создавай только недостающее. Не выдумывай исследования или результаты; отмечай неизвестное. Реализацию начинай после выбора архитектуры, проверяй результат по критериям и сохраняй опыт.

### Источники и проверка

NASA Systems Engineering Handbook, §4.0 [System Design Processes](https://www.nasa.gov/reference/4-0-system-design-processes/) и §4.4 [Design Solution Definition](https://www.nasa.gov/reference/4-4-design-solution-definition/): близкие инженерные механизмы — функциональная декомпозиция, интерфейсы, альтернативы и сравнение решений. Это не доказательство эффективности именно AFR-A. Целевой поиск выполнен, не систематический обзор. Сравнить AFR-A V2 с непосредственной разработкой и V1 на одинаковых задачах: доля повторно использованных компонентов, затраты поиска, новый код, время до результата, качество, число переделок. Экспериментальная проверка не проведена.

Отдельная будущая методология: синтез архитектуры из характеристик и ограничений. Здесь характеристики служат только входом и критериями выбора; алгоритм синтеза не разрабатывается.

## English — V2 execution contract

Architecture first, research second, implementation last. Before writing production code for any product, specify the intended outcome, draft a functional architecture V0, describe blocks, inputs, outputs, interfaces, control/data flows and a complete execution trace. Treat this as a provisional hypothesis, not a frozen design. Give V0 to an AI research agent: search for complete functional equivalents first, then primary research and reusable components for uncovered functions. Record queries, source links, evidence, limitations and licenses; compare alternatives, revise to V1, reuse complete products where appropriate, integrate available parts and implement only justified gaps. Test against acceptance criteria; revise the architecture when evidence contradicts it. Time-box search and report unknowns; permit small validation prototypes. No claimed novelty or performance without evidence. The attention-only tool agent example above illustrates the workflow, not an experiment. Compare with direct implementation and V1 on equal tasks and budgets. Status: proposed, independent validation pending. Deriving architecture from characteristics is a separate future method.
