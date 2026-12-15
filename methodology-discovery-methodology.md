# Methodology Discovery Methodology (MDM)

**Author:** Denis Konovalov  
**Version:** 1.0

## English

The goal is to automate the discovery of reusable engineering principles rather than individual solutions.

1. Read the existing methodology repository and extract its goals, principles and scope.
2. Search primary sources: dissertations, papers, historical software, source code, engineering interviews, invention histories and natural mechanisms.
3. Reconstruct documented decisions: what was done, why, under which constraints, and with what result (PRL).
4. Abstract the mechanism from its original application (RAM, CDO, TRM, HOM).
5. Formulate a reusable step-by-step methodology with a clear purpose, applicability, examples and limitations.
6. Compare against the existing collection. Reject duplicates or propose extensions instead of unnecessary new entries.
7. Evaluate practical value, transferability, feasibility and supporting evidence. Distinguish documented results from hypotheses; verify sources.
8. Present the strongest candidates for author review. After approval, publish a bilingual Markdown file and update the bilingual README. Integrate with UIC when relevant.
9. Repeat periodically, recording searched sources, rejected candidates and accepted methodologies.

### Automation

A Methodology Discovery Agent reads the repository at each run, searches for new engineering experience, extracts candidate principles, compares them with existing methods and generates a review report. Suggested cadence: daily. Do not invent evidence or publish unapproved proposals as established methodologies. A scheduled ChatGPT task or GitHub Actions with an AI agent could implement this workflow.

## Русская версия — методология создания методологий

Цель — автоматизировать поиск универсальных инженерных принципов, а не отдельных решений.

1. Прочитай существующий сборник методологий на GitHub, выдели цели, принципы и тематику.
2. Ищи первоисточники: диссертации, статьи, старые программы, исходники, интервью инженеров, историю изобретений и природные механизмы.
3. Восстанови причинно-следственные связи: что человек сделал, почему, при каких ограничениях и какого результата достиг (PRL).
4. Абстрагируй найденный механизм от исходной задачи (RAM, CDO, TRM, HOM).
5. Сформулируй универсальную пошаговую методологию: название, назначение, алгоритм, примеры и ограничения.
6. Сравни с существующими методологиями. Исключи дублирование; при необходимости предложи дополнение существующего метода.
7. Оцени практическую пользу, применимость к разным задачам, реализуемость и доказательность. Проверяй первоисточники, отделяй гипотезы от подтверждённых результатов.
8. Представь лучшие кандидаты автору. После одобрения опубликуй отдельный Markdown-файл на русском и английском языках, обнови двуязычный README и при необходимости UIC.
9. Повторяй цикл, сохраняя историю поиска, отклонённых и принятых кандидатов.

### Автоматизация

Methodology Discovery Agent при каждом запуске читает репозиторий, ищет инженерный опыт, извлекает принципы, сравнивает с существующими методологиями и формирует отчёт для проверки. Предлагаемая периодичность — ежедневно. Возможная реализация: автоматическая задача ChatGPT или GitHub Actions с ИИ-агентом. Не публикуй неподтверждённые или неодобренные предложения как установленные методологии.

**Ищи не только решения задач, но и универсальные способы их решения.**

This is a proposed workflow; automation and effectiveness have not yet been validated. / Это предлагаемая методология; автоматизация и эффективность пока не проверены.


## Пошаговый учебный пример (иллюстративный)

1. Найти новый метод диагностики.
2. Изучить индекс и источники по отказам.
3. Извлечь механизм локализации причины.
4. Сравнить с PFD и BDO.
5. Если дублирует, расширить существующий метод вместо нового.

Это сценарий применения, а не отчёт о выполненном эксперименте.
