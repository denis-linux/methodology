# Knowledge Frontier Methodology (KFM)
Author: Denis Konovalov
Version: 0.1 — hypothesis

## English
Intelligence draws on accumulated experience. Reconstruct the collective research path, identify the unresolved boundary, examine failed attempts and constraints, generate hypotheses and test them. Select a narrow field; collect papers, dissertations, code and experimental evidence; reconstruct causal steps; verify the candidate frontier against subsequent work; identify why progress stopped; generate alternative hypotheses; run controlled experiments; preserve negative and positive results. Ideas may originate from intuition, analogy or AI, but only evidence validates them. Related NFR, RND/FCC, PRL, RCCR and RFD. No search guarantees absolute novelty.

## Русский
Интеллект опирается на накопленный опыт. Восстанови коллективный путь исследователей, найди точку остановки, изучи неудачные попытки и ограничения, сформулируй гипотезы и проверь их. Выбери узкую область; собери статьи, диссертации, код и экспериментальные данные; восстанови причинные шаги; проверь границу по последующим работам; выясни причину остановки; предложи альтернативы; проведи контролируемые эксперименты; сохрани положительный и отрицательный опыт. Источник идеи может быть любым безопасным способом генерации гипотез, включая интуицию, аналогии и ИИ; достоверность медиумизма не установлена. Доказательством служат проверяемые данные, а не источник идеи. Связь с NFR, RND/FCC, PRL, RCCR и RFD. Абсолютную новизну поиск не гарантирует.

**Свобода генерации гипотез — строгость проверки результатов.**


## Worked example / Пошаговый учебный пример

**CPU inference — illustrative research path / иллюстративный поиск границы CPU-инференса**

1. Choose narrow task: accelerate quantized inference on AVX2 without changing outputs. / Выбираем узкую задачу: ускорить квантованный инференс AVX2 без изменения результатов.
2. Find latest relevant papers, implementations and benchmarks; verify later work. / Ищем статьи, реализации, бенчмарки и последующие работы.
3. Reconstruct each documented optimization and why it was introduced. / Восстанавливаем каждую документированную оптимизацию и её причину.
4. Question: where does speed stop improving? Profile to distinguish memory bandwidth, decoding and compute. / Где прекращается ускорение? Профилируем память, декодирование и вычисления.
5. If decoding dominates, hypothesize a vectorized or fused decoding kernel; search prior art. / Если доминирует декодирование, выдвигаем гипотезу векторного или объединённого ядра; проверяем аналоги.
6. Compare against original kernel at identical data and correctness criteria. / Сравниваем с исходным ядром на одинаковых данных и критериях корректности.
7. Only if evidence supports a previously unresolved contribution, report candidate novelty; otherwise save negative result. / Только при подтверждении нерешённого вклада сообщаем кандидат новизны, иначе сохраняем отрицательный результат.

Teaching rule / Правило обучения: preserve the question, evidence, decision and reason for each transition; distinguish actual observations from hypothetical steps. / Сохраняй вопрос, доказательство, решение и причину каждого перехода; отличай фактические наблюдения от гипотетических шагов.
