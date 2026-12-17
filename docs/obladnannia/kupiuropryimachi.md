# Купюроприймачі: розпіновка й підключення

Купюроприймачі й плати NAGLYAD, що з ними працюють.

- Розділ: Купюроприймачі
- Тип обладнання: купюроприймач
- Для кого: монтажник
- Редакція: 2026-12-05
- Сторінка: https://naglyad.com/dokumentatsiia/obladnannia/kupiuropryimachi

## Моделі й протоколи

| Модель | Протоколи | Плати NAGLYAD |
|---|---|---|
| CashCode MSM | ccNet, ID-003, CCS, імпульсний, MDB | Vendo PC-V2 - ccNet; N-Pay - ccNet, імпульсний |
| CashCode MVU | ccNet, BDP, CCS, імпульсний, MDB | Vendo PC-V2 - ccNet; N-Pay - ccNet, імпульсний |
| ITL NV9USB+ | SSP, eSSP, ccTalk, MDB, імпульсний, паралельний, бінарний, SIO | N-Pay - ccTalk, імпульсний |
| ICT P77 | ICT, ccTalk, імпульсний, MDB | N-Pay - ICT, ccTalk, імпульсний |
| ITL NV10USB | SSP, eSSP, ccTalk, MDB, імпульсний, паралельний, бінарний, SIO | N-Pay - ccTalk, імпульсний |
| JCM DBV-500 | ccNet, ID-003, ID-044, ID-008, MDB | Vendo PC-V2 - ccNet; N-Pay - ccNet |
| ICT A7 | ICT, імпульсний, MDB у V7, паралельний GPT у V7 | N-Pay - ICT, імпульсний |
| ICT XBA | ICT, імпульсний, MDB | N-Pay - ICT, імпульсний |
| ICT L77 і L77F | ccNet, ICT, ccTalk, імпульсний, MDB, паралельний у L77 | Vendo PC-V2 - ccNet через перетворювач TTL↔RS-232; N-Pay - ccNet, ICT, ccTalk, імпульсний |

Плата Vendo PC-V2 у водоматі N-AQUA й лимонадоматі N-SODA читає купюроприймач по ccNet з рівнями RS-232 на клемах VALIDATOR. [Плата N-Pay](../n-pay/ohliad.md) читає ccNet, ICT з рівнями TTL, ccTalk та імпульсний вихід. У протоколі ICT прилад передає номер купюри у своїй таблиці, тому таблицю номіналів у налаштуваннях плати задають за налаштуваннями номіналів приладу.

## Сторінки моделей

- [CashCode MSM: розʼєми, розпіновка й режими](kupiuropryimachi/cashcode-msm.md)
- [CashCode MVU: розʼєми, розпіновка й режими](kupiuropryimachi/cashcode-mvu.md)
- [ITL NV9USB+: розʼєми, розпіновка й режими](kupiuropryimachi/itl-nv9.md)
- [ICT P77: розʼєми, розпіновка й режими](kupiuropryimachi/ict-p77.md)
- [ITL NV10USB: розʼєми, розпіновка й режими](kupiuropryimachi/itl-nv10.md)
- [JCM DBV-500: розʼєми, розпіновка й режими](kupiuropryimachi/jcm-dbv-500.md)
- [ICT A7: розʼєми, розпіновка й режими](kupiuropryimachi/ict-a7.md)
- [ICT XBA: розʼєми, розпіновка й режими](kupiuropryimachi/ict-xba.md)
- [ICT L77 і L77F: розʼєми, розпіновка й режими](kupiuropryimachi/ict-l77.md)

Клеми VALIDATOR описано на сторінці [Плата Vendo PC-V2: розʼєми й розпіновка](../vendo/roziemy-i-rozpinovka.md).
