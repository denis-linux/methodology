# Absolute Minimum Methodology (AMM)

**Author:** Denis Konovalov  
**Version:** 1.0

## English — Do the absolute minimum

If two approaches produce equivalent required outcomes, choose the one requiring the least effort, time and resources. Additional effort has no intrinsic value when it does not improve the outcome.

1. Define the required outcome and acceptance criteria.
2. Search for a complete ready-made solution.
3. If unavailable, choose the simplest sufficient implementation.
4. Verify equivalence against all requirements, including safety, reliability, quality, licensing and maintenance.
5. Stop once requirements are satisfied. Add complexity only when it provides measurable necessary value.

Compare total lifecycle effort, not merely initial implementation time. For example, ten hours of development versus thirty minutes adapting an existing solution saves 95% of initial time if the outcomes are equivalent (illustrative, not measured). Learning or scientific novelty may themselves be required outcomes.

Related methodologies: RFR defines the result, AFR-A searches complete architectures, RUR reuses solutions, CFM removes excess, AMM minimizes unnecessary effort and defines when to stop.

## Русский — Делай абсолютный минимум

Если результат абсолютно тот же, какая разница, сколько усилий ты потратил? Возьми сразу готовое или сделай максимально просто и получи результат. Не выполняй дополнительную работу, если она не приносит дополнительной ценности.

1. Определи конечный результат и критерии приёмки.
2. Найди полностью готовое решение.
3. Если его нет, выбери максимально простую достаточную реализацию.
4. Проверь эквивалентность результата по всем требованиям, включая качество, безопасность, надёжность, лицензии и сопровождение.
5. Если требования выполнены, остановись. Усложняй только ради необходимого измеримого преимущества.

Учитывай полные затраты жизненного цикла, а не только время написания. Пример: 10 часов самостоятельной разработки против 30 минут адаптации готового решения — экономия 95% первоначального времени при одинаковом результате (условный пример, не эксперимент). Если целью является обучение или научная новизна, учитывай их как часть результата.

Связь: RFR определяет результат, AFR-A ищет готовую архитектуру, RUR переиспользует решения, CFM удаляет лишнее, AMM минимизирует ненужные усилия и задаёт критерий остановки.

**Не делай больше, если большее не даёт лучшего результата.**


## Пошаговый учебный пример (иллюстративный)

1. Нужен список файлов с размерами.
2. Определить формат результата.
3. Проверить готовые команды find и stat.
4. Выбрать достаточную комбинацию.
5. Проверить пробелы в именах и ошибки доступа.
6. Не писать отдельную программу без необходимости.

Это сценарий применения, а не отчёт о выполненном эксперименте.


## Историческая аналогия: Диоген и чашка
[HEM](historical-experience-mining.md) разбирает поздний античный анекдот о Диогене Синопском (Диоген Лаэртский, VI.37) как современную инженерную аналогию: сохранять функцию, искать более простое средство и исключать лишнее только после проверки. Предел оптимизации определяется обязательными требованиями, а не уничтожением цели. Это иллюстрация, не доказательство исторического алгоритма или эффективности метода.

## Минимальная мутация состояния / Minimal state delta (candidate, 2026-12-17)
Перед действием опиши текущее и целевое состояние, явно выдели изменяемые поля и сохраняемые инварианты. Проверь функциональное назначение канонического объекта и наличие готового артефакта. Используй нативную операцию: переименование вместо пересоздания, ссылка вместо копии, если не требуется независимый снимок. Не добавляй локальную миграцию к запросу на удалённое переименование без необходимости. Проверь итог и инварианты. Compare excess operations, missed requirements and invariant violations on rename-only, migration and immutable-snapshot fixtures. [Research](https://github.com/denis-linux/research/blob/main/studies/distributed-context-and-minimal-state-change/record.json). Эффективность отдельно не измерена.

## IFA/1 — минимизация обслуживания интеллекта (17.12.2026)
Автор идеи: Денис Коновалов. Расширение AMM, SHC, RASI, GPE; не доказано экспериментально. **УБИРАЙ ЛИШНИЕ ДЕЙСТВИЯ ИИ, НЕ УБИРАЯ НЕОБХОДИМЫЙ ИНТЕЛЛЕКТ.** Вход: модель, задача, ограничения, бюджет и baseline. Выход: проверенное распределение интеллектуальных и сервисных функций. Алгоритм: измерь → разложи pipeline → для каждого действия проверь необходимость → удали/переиспользуй/сожми/делегируй готовому инструменту либо оставь сильной модели → проверь качество и полные затраты → направь экономию на сложные решения при полезности → рефлексия и метаулучшение. Два-три слова являются короткими смысловыми ссылками, не универсальным лимитом reasoning. Пример: сильная модель диагностирует причину сбоя, скрипт собирает метрики, formatter оформляет проверенный результат. Контрпример: делегирование увеличивает задержку или искажает смысл; прямой путь лучше. Сравнить при одинаковой модели, бюджете и качестве; метрики correctness, transfer, latency, tokens, RAM, energy, errors. Не путать сокращение числа шагов человека, модели и всей системы; учитывать критический путь и стоимость каждого шага. [Архитектура](https://github.com/denis-linux/AGI/blob/main/INTELLIGENCE-FIRST-ARCHITECTURE.md).
EN: Remove service overhead, not necessary reasoning; compare full-system costs and validated outcomes.
