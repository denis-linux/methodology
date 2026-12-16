# Passive Outcome Methodology (POM)
Author: Denis Konovalov | Version 0.2 | Draft hypothesis

Every activity produces an intended (active) outcome and incidental (passive) outcomes. The latter may accumulate and eventually outweigh the intended outcome.

## Examples
- Delivery by car earns money but incurs fuel costs and vehicle wear. Cycling may also develop endurance, although net income, safety and physical strain must be compared.
- Researching AI intelligence can incidentally improve the researcher's own thinking, creating a potential positive feedback loop.
- Automation produces a completed task and may free future time; teaching produces income and may deepen knowledge.

## Procedure
1. Define the intended outcome.
2. Identify positive and negative incidental effects on health, knowledge, skills, time, money and resources.
3. Estimate cumulative effects over a relevant time horizon.
4. Compare alternative ways to achieve the same intended outcome.
5. Measure actual effects and revise the choice.

```mermaid
flowchart TD
 A[Activity] --> B[Active outcome]
 A --> C[Passive benefits]
 A --> D[Passive costs]
 B --> E[Overall assessment]
 C --> E
 D --> E
 E --> F[Compare alternatives]
```

Choose activities not only by what they produce, but also by how they change the person performing them. Self-improvement does not guarantee higher income. The hypothesis remains unvalidated.

---

# Методология пассивного результата (POM)
Автор: Денис Коновалов | Версия 0.2 | Черновик гипотезы

Любая деятельность может иметь целевой (активный) результат и сопутствующие (пассивные) последствия. Последние могут накапливаться и со временем оказаться значимее основной цели.

## Примеры
- Курьер на машине получает деньги, но расходует топливо и ресурс автомобиля. Велосипед может дополнительно развивать выносливость; необходимо сравнивать чистый доход, безопасность и нагрузку.
- Исследуя способы улучшения интеллекта ИИ, исследователь может одновременно находить способы улучшения собственного мышления. Возможна положительная обратная связь: развитие исследователя помогает совершенствовать ИИ.
- Автоматизация выполняет задачу и освобождает будущее время. Преподавание приносит доход и может углублять знания.

## Алгоритм
1. Определить основной результат.
2. Выявить пассивные приобретения и потери: здоровье, интеллект, навыки, время, деньги, ресурсы.
3. Оценить накопительный эффект, например за год.
4. Сравнить альтернативные способы достижения той же цели.
5. Проверять реальные последствия и корректировать выбор.

```mermaid
flowchart TD
 A[Деятельность] --> B[Активный результат]
 A --> C[Пассивная польза]
 A --> D[Пассивные потери]
 B --> E[Совокупная оценка]
 C --> E
 D --> E
 E --> F[Сравнение альтернатив]
```

## Главный принцип
Выбирай деятельность не только по тому, что она производит, но и по тому, кем она делает тебя в процессе производства.

Развитие себя не гарантирует роста дохода. Методология пока не проверена экспериментально; критерии оценки и способы измерения будут уточняться в следующих версиях.

## v0.2 — State-transition extension / Расширение: переход состояния
Treat each action as both a deliverable and a transition of the executor's state. Record direct output separately from changes in capabilities, health, time, assets, liabilities and external effects. Compare feasible trajectories over a fixed horizon, not just immediate output. Preserve hard safety, quality and consent constraints; use Pareto comparison rather than invented weights. Avoid double-counting future savings and asset value. Include rest and maintenance as legitimate alternatives. Use ALG-0046 and MCIM rather than a duplicate algorithm.

Алгоритм: (1) зафиксировать обязательный результат и ограничения; (2) описать исходное состояние исполнителя; (3) найти альтернативы, включая совмещение совместимых целей и готовые функциональные аналоги; (4) оценить прямой результат и переход состояния, включая скрытый износ и восстановление; (5) сравнить траектории на одинаковом горизонте, не суммируя несопоставимые единицы; (6) провести ограниченный эксперимент и измерить перенос навыка на новые задачи; (7) сохранить проверенный механизм или отрицательный результат. При неизвестных последствиях указать диапазон или UNKNOWN. Не считать саморазвитие гарантией дохода и не требовать продуктивности от отдыха.

Пример: сравнить решение задач ИИ с вариантом, где проверенные алгоритмы дополнительно сохраняются и используются на новых задачах. Учитывать стоимость извлечения, проверки, хранения и поиска. Контрпример: дорогая библиотека неиспользуемых навыков или ухудшение качества ради обучения. Проверка: равные бюджеты, одинаковый обязательный результат, независимые новые задачи, накопленная стоимость, регрессии, контроль без сохранения. Эффективность не измерена.

Research: https://github.com/denis-linux/research/blob/main/studies/activity-state-transition/README.md
Canonical algorithm: https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0046.json
