# Dual-Agent Iterative Refinement (DAIR)

**Author:** Denis Konovalov
**Version:** 1.0

## English
Define goal and quality criteria. Agent A produces a baseline; agent B identifies specific deficiencies and proposes corrections; A revises; independent tests compare versions. Preserve the best version, repeat until target, plateau or budget. Test 0, 1, 2, 4, 8 iterations across representative tasks, comparing single-agent and two-agent workflows at equal budgets. Record quality, latency, tokens and regressions. Perfect answers and monotonic improvement are not guaranteed. Apply the same feedback loop to ordinary actions and attention.
Related work: [Self-Refine](https://arxiv.org/abs/2303.17651), [Reflexion](https://arxiv.org/abs/2303.11366), [Multiagent Debate](https://arxiv.org/abs/2305.14325).
## Русский
1. Опиши цель и критерии. 2. ИИ №1 выполняет задачу. 3. ИИ №2 находит недостатки и формулирует инструкции. 4. Первый улучшает результат. 5. Независимые тесты сравнивают версии. 6. Сохраняй лучшую версию. 7. Повторяй до цели, плато или исчерпания бюджета. Исследуй 0, 1, 2, 4, 8 итераций на наборе задач, сравнивай одного и двух агентов при равном бюджете. Измеряй качество, время, токены и регрессии. Идеальность не гарантируется. Цикл применим к действиям и направлению внимания. Отличие от IIM — разделение ролей и измерение оптимального числа итераций.

Proposed methodology; effectiveness requires validation. / Предлагаемая методология; эффективность требует проверки.


## Пошаговый учебный пример (иллюстративный)

1. Написать инструкцию диагностики RAM.
2. Агент A пишет черновик.
3. Агент B замечает путаницу MemFree и MemAvailable.
4. A исправляет.
5. Независимый тест сверяет значения.
6. Сохраняем лучшую версию.

Это сценарий применения, а не отчёт о выполненном эксперименте.
