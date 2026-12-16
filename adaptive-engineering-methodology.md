# Adaptive Engineering Methodology (AEM)

**Author:** Denis Konovalov  
**Version:** 1.0

A practical workflow for turning ideas into efficient, automated engineering solutions.

## Workflow

1. **Discover.** Prefer searching GitHub, open-source implementations, scientific papers and doctoral dissertations before building. This is a mandatory default gate within a bounded search budget; exceptions require a justified reason.
2. **Adapt.** If a suitable implementation exists, adapt it to your hardware and requirements. Remove unnecessary components and computations.
3. **Research.** If optimization fails, consult dissertations and scientific literature for alternative algorithms and architectures.
4. **Build.** If no suitable solution exists, or existing approaches are unsuitable, start implementing according to your own requirements. After three or four concrete development steps, search again using your improved understanding. If a suitable implementation appears, reuse or adapt it; otherwise continue independently, drawing on research literature.
5. **Optimize.** Preserve required functionality while reducing computational cost, latency and resource consumption. Verify improvements against a working baseline.
6. **Automate.** Turn repeatable manual operations into reliable automated processes.

Always revisit existing work. Many apparently new problems have already been addressed, although an appropriate solution is not guaranteed to exist.

**The two central engineering objectives are optimization and automation.**

## Русская версия — как правильно создавать

1. **Найди готовое.** Ознакомься с открытым кодом на GitHub и других площадках, научными статьями и диссертациями. Скорее всего, кто-то уже проходил похожий путь. Этот этап обязателен по умолчанию в пределах бюджета поиска; исключение требует обоснования.
2. **Адаптируй.** Если нашёл готовое решение, оптимизируй его под своё железо и требования. Убери лишние компоненты и вычисления.
3. **Изучи исследования.** Если оптимизация не работает, ищи аспирантские работы, диссертации и научные статьи. Рассмотри другие алгоритмы и архитектуры.
4. **Создавай самостоятельно.** Если готового решения нет, подходов слишком много или ты хочешь реализовать собственный подход, просто начни делать по своим параметрам. После третьего-четвёртого практического шага снова поищи готовые реализации: теперь ты лучше понимаешь, что искать. Если найдёшь подходящее решение, используй или адаптируй его. Если нет — продолжай самостоятельно, опираясь на научные исследования.
5. **Оптимизируй.** Сохраняя необходимую функциональность, сокращай вычисления, время и потребление ресурсов. Проверяй улучшения относительно рабочей версии.
6. **Автоматизируй.** Превращай повторяющиеся ручные действия в надёжные автоматические процессы.

Всегда возвращайся к поиску готовых решений. Часто инженер не изобретает велосипед, а модернизирует уже существующий. При этом наличие подходящего решения не гарантировано.

**Две ключевые задачи инженера — оптимизация и автоматизация.**


## Пошаговый учебный пример (иллюстративный)

1. Создать локальный OCR.
2. Найти готовый движок.
3. Проверить совместимость и качество на выборке.
4. Если не подходит, сделать минимальный адаптер.
5. После нескольких шагов повторить поиск.
6. Автоматизировать проверенный процесс.

Результат считается подтверждённым только после выполнения проверок; пример не является отчётом о проведённом эксперименте.

## Фундаментальное правило RFO/1 — 17.12.2026
**НЕТ СМЫСЛА НИЧЕГО ДЕЛАТЬ С НУЛЯ. БЕРИ ГОТОВОЕ И ОПТИМИЗИРУЙ ПОД СВОИ НУЖДЫ, ПАРАМЕТРЫ И ЖЕЛЕЗО.**
Применяй [CBA v0.2 / RFO](constraint-based-adaptation.md): сначала поиск готового решения и готовой оптимизации, затем настройка, замена или композиция, проверка причинного эффекта на целевом железе. Новая реализация — только для обоснованного пробела после ограниченного поиска. Сохраняй качество, права, лицензии и откат. Гипотеза эффективности требует измерений.
