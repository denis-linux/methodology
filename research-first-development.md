# Research-First Development (RFD) / Разработка через исследование
**Author / Автор:** Denis Konovalov
**Version:** 0.1 — draft / черновик

## Principle / Принцип
Research first to determine what to build and whether it needs building at all; then develop the simplest sufficient solution. Research and development are two macro stages with feedback, not rigid waterfall phases. / Сначала исследуй, что создавать и нужно ли создавать самостоятельно; затем реализуй минимально достаточное решение. Исследование и разработка — два глобальных этапа с обратной связью, а не жёсткий водопад.

## Workflow / Рабочий процесс
| Stage / Этап | Methods / Методологии | Action / Действие |
|---|---|---|
| Goal / Цель | GFM, RFR | Define outcome, constraints and acceptance metrics / Определить результат, ограничения и метрики |
| Experience / Опыт | PRL, SEE, ARM, RCF | Search papers, dissertations, surveys, documentation; reconstruct mechanisms / Изучить статьи, диссертации, документацию и восстановить механизмы |
| Reuse / Готовое | AFR-A, RUR, AMM | Search GitHub/GitLab for whole architecture then components; inspect code, tests, licenses / Найти целую архитектуру, затем компоненты; проверить код, тесты, лицензии |
| Alternatives / Альтернативы | RAM, RAM-A, CDO, TRM, HOM, FMD | Study nature, mature technologies and old software / Изучить природу, зрелые технологии и старое ПО |
| Novelty / Новизна | NFR, RND, RCCR | Only if needed: locate frontier, reconstruct context, verify gaps / При необходимости найти границу знаний и проверить пробелы |
| Architecture / Архитектура | RSE, MCIM, LSM | Compare A/B/C, interfaces, data flow, costs, risks; prototype uncertain assumptions / Сравнить А/Б/В, интерфейсы, потоки, затраты и риски |
| Build / Реализация | RFR, AMM, AFR, AEM | Reuse and implement missing parts; establish working baseline / Переиспользовать и реализовать недостающее |
| Validate / Проверка | DAIR, PFD | Independent tests, baseline comparison, rollback / Независимые тесты, сравнение, откат |
| Optimize / Оптимизация | CFM, BDO, UIC, RDI | Clean safely, profile and improve measured bottlenecks / Безопасная чистка, профилирование и улучшение узких мест |
| Automate / Автоматизация | TFM, MAM, SDA | Create reusable tools and instructions / Создать инструменты и инструкции |
| Improve / Улучшение | IIM, MCIM, EEA | Save evidence, failures and experience; iterate within budget / Сохранить опыт и неудачи, повторять в рамках бюджета |

## I. Research / Исследование
Stages 1–6 above. Sources: GitHub, GitLab, arXiv, OpenAlex, Semantic Scholar, Google Scholar, dissertations, patents, technical documentation, real-world analogies and verified personal experience. Tools: search MCP, LLM for extraction and critique, citation graphs, local code inspection, small experiments. Record sources, evidence, uncertainty, rejected alternatives and cost. AI claims must be checked. Research output: research.md, architecture.md, component inventory, acceptance criteria and implementation plan. Gate: at least one feasible approach, checked reuse candidates, known risks, testable next step. Time-box search; use prototypes to resolve uncertainty. No requirement to apply every methodology.
 
Этапы 1–6 таблицы. Источники: GitHub, GitLab, arXiv, OpenAlex, Semantic Scholar, Google Scholar, диссертации, патенты, документация, реальные аналогии и проверенный личный опыт. Инструменты: поисковые MCP, ИИ для извлечения и критики, графы цитирования, чтение исходников, малые эксперименты. Фиксируй источники, доказательства, неопределённость, отклонённые варианты и затраты. Проверяй выводы ИИ. Выход: research.md, architecture.md, список компонентов, критерии приёмки и план. Переход: есть реализуемый вариант, проверены готовые аналоги, известны риски и следующий проверяемый шаг. Ограничивай поиск бюджетом; проверяй неизвестное прототипом. Не обязательно применять все методологии.

## II. Development / Разработка
Stages 7–11. Preserve baseline, build minimum working product, test correctness and safety, optimize only measured bottlenecks, automate repeatable work, document usage and save experience. Deliver source code, tests, benchmark results, README and reproducible setup. Return to research when assumptions fail or a fundamental bottleneck cannot be resolved. Stop when acceptance criteria are met or budget exhausted; report unmet requirements.
 
Этапы 7–11. Сохрани исходный эталон, собери минимальный работающий продукт, проверь корректность и безопасность, оптимизируй измеренные узкие места, автоматизируй повторяемые действия, документируй использование и сохраняй опыт. Выход: исходники, тесты, бенчмарки, README и воспроизводимая установка. Возвращайся к исследованию при опровержении предположений или фундаментальном ограничении. Остановись при выполнении критериев либо исчерпании бюджета; сообщи о невыполненных требованиях.

## Repository structure / Структура репозиториев
Proposal: research-methodology and development-methodology as two future specialized repositories; retain this repository as canonical shared library until separation is useful. No duplication of source methods; use links and versioned references. / Предложение: два будущих специализированных репозитория research-methodology и development-methodology; текущий сборник оставить общей канонической библиотекой до обоснованного разделения. Не дублировать методы, использовать ссылки и версии.

## Validation / Проверка
Compare with direct development on comparable tasks: total research + development time, rework, quality, cost, reuse rate, reproducibility. Research overhead may outweigh benefits on simple tasks. / Сравни с прямой разработкой на сопоставимых задачах: суммарное время исследования и разработки, переделки, качество, стоимость, доля переиспользования, воспроизводимость. Для простых задач исследование может быть избыточным. Method not yet validated / Метод пока не проверен.


## Worked example / Пошаговый учебный пример

**Linux Agent — illustrative workflow / иллюстративный сценарий Linux Agent**

1. Need: automate Linux diagnostics. / Потребность: автоматизировать диагностику Linux.
2. Question: is a complete agent already available? Search repositories and documentation; compare permissions and tool support. / Есть ли готовый агент? Ищем репозитории и документацию, сравниваем права и инструменты.
3. If no complete fit, identify reusable components: local LLM, memory and disk commands, tool registry. / Если целого решения нет, выделяем готовые компоненты: локальная модель, команды памяти и диска, реестр инструментов.
4. Design architecture: request → instruction lookup → tool execution → verification. / Архитектура: запрос → поиск инструкции → инструмент → проверка.
5. Research gate: define one test, e.g. report available RAM against /proc/meminfo. / Критерий перехода: тест доступной RAM по /proc/meminfo.
6. Build only missing adapter; run test, record failure or success. / Реализуем только недостающий адаптер, запускаем тест, фиксируем результат.
7. If wrong, return to research; if correct, save reusable instruction and extend to disk. / При ошибке возвращаемся к исследованию; при успехе сохраняем инструкцию и расширяем на диск.

Teaching rule / Правило обучения: preserve the question, evidence, decision and reason for each transition; distinguish actual observations from hypothetical steps. / Сохраняй вопрос, доказательство, решение и причину каждого перехода; отличай фактические наблюдения от гипотетических шагов.
