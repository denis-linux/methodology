# Этап 07 — Извлечение концепции

**Статус:** существующая методология, скопирована из [EDM](../experience-decoding-methodology.md) (исходный blob: dd8d868ad90e4fc5182f1ad2c94365824001956c). Это снимок; канонический файл остаётся в корне. Существование методологии не означает её экспериментальную валидацию.

**Выход этапа:** Переносимый принцип и условия применимости.

---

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

## SDIA v1.0 — исполнимый контракт этапа 07

Вход: experience.jsonl, цель, контекст.

Действие: Выдели причинный механизм, сформулируй условия, шаги, результат и контрпримеры. Сравни альтернативные объяснения и отдели корреляцию от причины. Предложи перенос на новые задачи; не считать принцип доказанным до 08.

Выход: `principles.json` по [общему контракту](execution-protocol.md). Сохрани наблюдаемые данные, ссылки на доказательства, статус, остаток бюджета и версию входов.

Критерий перехода / ветка ошибки: Есть проверяемая инструкция-кандидат с границами применимости; иначе 06 или 03.

Следующий этап: 08.

Учебный пример (условный, не измерение): Принцип: сначала сопоставить намерение с разрешённым инструментом, затем проверить аргументы и результат.

Проверка: независимый исполнитель должен воспроизвести шаг по указанным входам и получить артефакт с проверяемыми доказательствами. Сравнить с прежним способом при одинаковом бюджете; отсутствие данных означает unknown/blocked. Не присваивать done без фактического результата.

### Готовая команда для ИИ
> Выполни этап 07 по данному контракту. Прочитай входные артефакты и проверь их версии. Выдели причинный механизм, сформулируй условия, шаги, результат и контрпримеры. Сравни альтернативные объяснения и отдели корреляцию от причины. Предложи перенос на новые задачи; не считать принцип доказанным до 08. Запиши principles.json, доказательства и статус. Есть проверяемая инструкция-кандидат с границами применимости; иначе 06 или 03. Не выдумывай действия или метрики; соблюдай права и бюджет.

### English execution summary
Input: previous validated artifacts and authorized constraints. Output: principles.json. Execute the stated stage, record evidence, apply the transition gate, and proceed to 08 only when justified. Experimental validation pending.
