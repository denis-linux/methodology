# Этап 01 — Определение цели

**Статус:** существующая методология, скопирована из [GFM](../goal-first-methodology.md) (исходный blob: c2240357106fa3dd6deaa60eb5dc7fe9c0938487). Это снимок; канонический файл остаётся в корне. Существование методологии не означает её экспериментальную валидацию.

**Выход этапа:** Желаемый результат и тесты приёмки.

---

# Goal-First Methodology (GFM)

**Author:** Denis Konovalov  
**Version:** 1.1

## Principle

Define the desired outcome before starting work. A clear goal guides attention, decisions and actions even when the complete path is unknown.

1. State a specific desired outcome.
2. Identify observable criteria for success.
3. Choose actions aligned with the outcome.
4. Act without requiring a complete plan.
5. Monitor progress and adapt the approach.

## Personal examples

- Music: the author wanted to create a track that would appeal to most listeners, chose guitar and drums based on personal preferences, and reports receiving unusually broad positive feedback.
- GTA 6 port optimization: the author set goals of running the project on an RTX 3050 and reaching first place in Yandex search results, and reports achieving both.

These are personal accounts, not independently verified evidence of priority or universal effectiveness. Goal setting can guide attention and behavior but does not guarantee outcomes.

## Detailed Outcome Specification (DOS)

Before purposeful action, articulate the intention and describe the desired final outcome in concrete, recognizable terms. The route may remain unknown and change as evidence emerges, within ethical and practical constraints.

Specify the event, circumstances, participants, relevant details and observable success criteria. Distinguish a desired outcome from a prediction of what will actually happen.

For recognition of events by predefined markers and the author's personal observation, see [Synchronization Methodology (SM)](../synchronization-methodology.md).

### Prospective test

Record dated descriptions before events occur, define exact and partial matches in advance, retain misses as well as hits, and compare against plausible base rates. Avoid changing the criteria after the event. Respect other people's autonomy.

## Русская версия — сначала поставь цель

Прежде чем начинать работу, сформулируй не просто действие, а желаемый конечный результат.

1. Поставь конкретную цель.
2. Определи признаки её достижения.
3. Выбери действия, приближающие к цели.
4. Начни действовать, даже если весь путь ещё неизвестен.
5. Сверяй результат с целью и корректируй подход.

### Личный опыт автора

При создании музыкального трека автор поставил цель написать композицию, которая понравится большинству слушателей. Выбрал гитару и барабанную партию, исходя из собственных предпочтений. По его словам, трек получил особенно широкое одобрение.

При оптимизации порта GTA 6 автор заранее поставил две цели: запуск на RTX 3050 и первое место в поисковой выдаче Яндекса. По его свидетельству, обе цели были достигнуты.

Эффект может субъективно восприниматься как магический. Конкретная цель помогает направлять внимание, замечать возможности и выбирать действия. Она не гарантирует результат. Примеры основаны на личном опыте, без независимой проверки первенства или популярности.

**Сначала реши, чего хочешь достичь. Только потом решай, что делать.**

## Детальное описание желаемого будущего (DOS)

Перед целенаправленным действием сформулируй намерение и подробно опиши конечный результат. Необязательно заранее знать путь достижения цели: он может меняться с учётом обстоятельств, этических и практических ограничений.

Опиши событие, условия, участников, конкретные детали и наблюдаемые признаки достижения цели. Отличай желаемый результат от прогноза того, что действительно произойдёт.

Распознавание событий по заранее заданным признакам и личное наблюдение автора вынесены в [методологию синхронизации (SM)](../synchronization-methodology.md).

### Как исследовать

Заранее фиксировать датированные описания, определять критерии точного и частичного совпадения, учитывать как совпадения, так и несовпадения, сравнивать с ожидаемой частотой случайных совпадений. Не менять критерии после события и уважать самостоятельность других людей.

**Сначала опиши намерение и конечный результат. Путь может оставаться открытым.**

## SDIA v1.0 — исполнимый контракт этапа 01

Вход: Пользовательская цель, ограничения, бюджет, предыдущий checkpoint.

Действие: Раздели цель на обязательные и желательные свойства; зафиксируй исходную метрику, пороги, условия проверки и разрешённые действия. Не меняй цель ради метрики.

Выход: `goal.json` по [общему контракту](execution-protocol.md). Сохрани наблюдаемые данные, ссылки на доказательства, статус, остаток бюджета и версию входов.

Критерий перехода / ветка ошибки: Цель проверяема и критерии согласованы; иначе уточнить существенные неизвестные или зафиксировать допущения.

Следующий этап: 02.

Учебный пример (условный, не измерение): Цель: корректно отвечать на запросы о RAM; тесты обычных формулировок, отрицаний и ошибок.

Проверка: независимый исполнитель должен воспроизвести шаг по указанным входам и получить артефакт с проверяемыми доказательствами. Сравнить с прежним способом при одинаковом бюджете; отсутствие данных означает unknown/blocked. Не присваивать done без фактического результата.

### Готовая команда для ИИ
> Выполни этап 01 по данному контракту. Прочитай входные артефакты и проверь их версии. Раздели цель на обязательные и желательные свойства; зафиксируй исходную метрику, пороги, условия проверки и разрешённые действия. Не меняй цель ради метрики. Запиши goal.json, доказательства и статус. Цель проверяема и критерии согласованы; иначе уточнить существенные неизвестные или зафиксировать допущения. Не выдумывай действия или метрики; соблюдай права и бюджет.

### English execution summary
Input: previous validated artifacts and authorized constraints. Output: goal.json. Execute the stated stage, record evidence, apply the transition gate, and proceed to 02 only when justified. Experimental validation pending.
