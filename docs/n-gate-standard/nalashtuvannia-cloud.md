# Налаштування в CLOUD і N-GATE

- Пристрій: N-GATE STANDARD
- Для кого: монтажник
- Редакція: 2026-12-06
- Сторінка: https://naglyad.com/dokumentatsiia/n-gate-standard/nalashtuvannia-cloud

Розділи «Порти плати», «Двері й ворота» й «Телеметрія» в CLOUD, вкладки контролера в N-GATE, дії й правила в STANDARD ті самі, що в PRO:

- [Налаштування PRO в CLOUD](../n-gate-pro/nalashtuvannia-cloud.md);
- [Канали: вкладка «Порти»](../n-gate-pro/kanaly-i-porty.md);
- [Як контролер відчиняє: дії й правила](../n-gate-pro/dii-i-pravyla.md);
- [Стан дверей і тривога](../n-gate-pro/stan-dverei.md);
- [Перевірка доступу й журнал контролера](../n-gate-pro/perevirka-dostupu.md);
- [Вкладка «Тест» у N-GATE](../n-gate-pro/perevirka-montazhu.md#вкладка-тест-у-n-gate).

У N-GATE контролер додають з моделлю «NGATE Standard», див. [Контролер у N-GATE](../n-gate/kontroler.md).

## Відмінності STANDARD

| Де | Що в STANDARD |
|---|---|
| CLOUD, «Порти плати → Реле» | «Реле 1» і «Реле 2» - клеми RELAY_1 і RELAY_2 |
| CLOUD, «Порти плати → Виходи» | «Вихід 1» і «Вихід 2» - розʼєм OUT1/2, поле «У спокої», див. [Виходи OUT1 і OUT2](roziemy-i-rozpinovka.md#виходи-out1-і-out2) |
| CLOUD, «Порти плати → Входи» | «Вхід 1»…«Вхід 4» - клеми INPUT_4…INPUT_1, див. [Колодка](roziemy-i-rozpinovka.md#колодка) |
| CLOUD, «Двері й ворота → Дзвінок» | діє: «Ворота» й «Напрям», які відчиняє дзвінок з номера з бази доступу; заводське - «Ворота» 0, «Будь-який» |
| N-GATE, вкладка «Порти» | «Реле 1» ставте на «Канал 1», «Реле 2» - на «Канал 2». Блок «Вхідний дзвінок» діє |
| порт зчитувача | один, «Зчитувач 1» в N-GATE; нову привʼязку порт бере після перезапуску контролера, див. [Порт зчитувача](roziemy-i-rozpinovka.md#порт-зчитувача) |
