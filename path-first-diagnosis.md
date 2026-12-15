# Path-First Diagnosis (PFD)

**Author:** Denis Konovalov  
**Version:** 1.0

A practical lesson distilled from a year of engineering and research experience. The principle sounds simple, but learning to apply it took time.

## Principle

When an implementation repeatedly fails from the very beginning, even with AI assistance, do not automatically invest more effort in the same approach. First question the path, not the goal.

1. Separate the desired outcome from the chosen implementation.
2. Check assumptions, prerequisites and technical feasibility.
3. Test the smallest reproducible case.
4. Compare alternative approaches and change direction when evidence supports doing so.

Difficulty alone does not prove that the path is wrong. It is a signal to reassess rather than blindly persist.

## Русская версия — сначала проверь путь

Если с самого начала ничего не получается, даже при помощи нейросети, не нужно бесконечно пытаться заставить работать выбранное решение. Первым делом следует проверить, правильно ли выбран сам путь.

Не отказывайся от цели только потому, что не работает конкретный способ её достижения. Отдели цель от реализации, проверь исходные предположения и рассмотри альтернативные способы.

Это не означает, что любую сложную задачу нужно бросать. Повторяющиеся неудачи — повод пересмотреть подход.

**Не увеличивай усилия, пока не проверил направление.**


## Пошаговый учебный пример (иллюстративный)

1. Скрипт не подключается к серверу.
2. Отделить цель получения данных от SSH.
3. Проверить минимальное соединение и права.
4. Если SSH недоступен, проверить разрешённый API.
5. Выбрать рабочий путь и повторить тест.

Результат считается подтверждённым только после выполнения проверок; пример не является отчётом о проведённом эксперименте.
