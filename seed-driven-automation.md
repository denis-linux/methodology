# Seed-Driven Automation (SDA)
**Author:** Denis Konovalov · **Version:** 0.1

## English
A human need not specify an entire algorithm. Provide a seed of experience: a draft, example, successful demonstration, or recorded trajectory. AI infers the goal and constraints, separates essential steps from incidental behavior, proposes a generalized procedure, searches for existing tools, builds only missing capabilities, tests on unseen cases and registers the validated skill. Ask for the smallest additional example or correction when intent is ambiguous. A demonstration is evidence, not proof of intent or permission to act.

Examples: expand a rough message while preserving intent; record observations, actions and outcomes in Doom to bootstrap imitation learning, then evaluate and refine in a simulator; record an engineering workflow and convert it into a parameterized tested script. A single example may suffice for familiar tasks, but complex policies may need multiple demonstrations and corrective feedback. Compare against learning from scratch at equal quality: human time, samples, compute, success on unseen cases and safety errors. Related established approaches: learning from demonstration, imitation learning, programming by example, in-context learning. Novelty and benefits not established.

## Русский
Человеку необязательно формализовать алгоритм. Достаточно передать зерно опыта: черновик, пример, успешную демонстрацию или запись действий. ИИ извлекает намерение и ограничения, отделяет существенные шаги от случайных, обобщает процедуру, ищет готовые инструменты, создаёт недостающие, проверяет на новых задачах и сохраняет проверенный навык. При неоднозначности запрашивает минимальный дополнительный пример или исправление. Демонстрация не доказывает намерение и не предоставляет полномочия.

Примеры: черновик сообщения → готовый текст с сохранением намерения; Doom → запись наблюдений, действий и результатов человека → обучение по демонстрациям → проверка и улучшение в симуляторе; рабочий процесс инженера → параметризованный скрипт с тестами. Одного примера иногда достаточно, но сложные стратегии требуют нескольких демонстраций и обратной связи. Сравнить с обучением с нуля при одинаковом качестве: время человека, число примеров, вычисления, успех на новых задачах и ошибки безопасности. Научные аналоги: imitation learning, learning from demonstration, programming by example, in-context learning. Новизна и эффективность требуют проверки.


## Пошаговый учебный пример (иллюстративный)

1. Человек показывает диагностику диска.
2. Записать команду df и нужные поля.
3. Отделить обязательные действия от случайных.
4. Создать инструкцию с параметром пути.
5. Проверить на других файловых системах.
6. Сохранить навык.

Это сценарий применения, а не отчёт о выполненном эксперименте.

## Discriminating demonstrations / Различающие демонстрации (candidate)
When multiple policies fit a demonstration, select a safe input on which they disagree and request the smallest additional example that resolves material ambiguity. Compare with random example selection at equal human effort on unseen tasks. Preserve uncertainty when no safe test exists. / Если примеру соответствуют разные правила, запроси минимальный безопасный пример, различающий их. Проверяй перенос на новых задачах. Experimental validation pending. See https://github.com/denis-linux/research/blob/main/studies/agi-second-pass-mechanism-audit/README.md


## Minimum viable seed and predictive completion — 17.12.2026
Дополнение SDA: передавать цель, исходное состояние, ограничения и критерий успеха; ИИ реконструирует варианты конечного результата, прогнозирует вперёд, назад и из промежуточного состояния, ищет готовые конечные решения и делегирует только недостающее. Запрашивать у человека минимальный различающий факт. Доли 3–5% участия человека и 95–97% делегирования — целевая гипотеза, не измеренный факт и не гарантия. Сравнить полное описание, частичную архитектуру, цель+ограничения и короткое зерно по человеческому времени, качеству, уточнениям, повторной работе и стоимости. EN: Infer candidate endpoints and search existing outcomes before developing the seed. Compare seed sizes at matched quality; preserve human approval and uncertainty.
