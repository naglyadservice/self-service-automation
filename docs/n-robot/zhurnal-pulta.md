# Журнал пульта

- Пристрій: N-ROBOT
- Для кого: монтажник
- Редакція: 2026-11-23
- Сторінка: https://naglyad.com/dokumentatsiia/n-robot/zhurnal-pulta

Де лежить журнал пульта й журнал скрипту запуску: [Встановлення й автозапуск](vstanovlennia.md).

## Повідомлення журналу

| Повідомлення | Значення |
|---|---|
| [DIAG] START version=… commit=… | запуск пульта; номер збірки |
| [DIAG] HB commit=… uptime=… | періодичний запис «пульт працює» |
| [DIAG] guard RESTORE reason=… | сторож повернув вікно на весь екран |
| [MAIN] restart: exit 75, the supervisor starts us again | перезапуск пульта командою |
| [Rele] / [BillAcceptor] / [BPOS] / [CardReader] Connected successfully. | пристрій підключено |
| [Rele] Initialization failed: … | перша спроба підключення невдала; причина після двокрапки |
| […] Reconnect attempt failed. … | повторна спроба підключення невдала |
| [Rele] Health check failed, triggering reconnect | порт плати реле закрито; пульт підключається знову |
| [RELE PROTOCOL] Serial Port Opened: … | порт плати реле відкрито |
| [RELE PROTOCOL] Invalid CRC. Sliding window to resync. | пошкоджений кадр від плати |
| [RELE SERVICE] data received: { …, inputs: 'ABCD', … } | новий стан входів In4 In3 In2 In1 |
| [RELE SERVICE] Pulse on N: … | увімкнення реле; розбір нижче на цій сторінці |
| [RELE SERVICE] Signal detected. Starting 5s timer... | In3 = 1 після коду програми |
| [RELE SERVICE] Signal LOST or CHANGED! Resetting timer. | In3 зник до 5 с; відлік заново |
| [RELE SERVICE] Power loss detected IN2. Triggering open exit gate. | спад In2; виїзд |
| [RELE SERVICE] IN2 dropped. Delaying '0000' UI status for 15000ms... | початок затримки 15 с |
| [RELE SERVICE] exit gate owed after restart: pulsing … | виїзд після перезапуску пульта |
| [RELE SERVICE] exit gate owed record is stale … | запис про авто в боксі старший за 2 год, виїзд не відкривається |
| [QUEUE MANAGER] Program added. Queue length: N/2 | програма в черзі |
| [QUEUE MANAGER] Executing program … | запуск програми з черги |
| [QUEUE MANAGER] Failed to start program … Traffic light wait timed out after 120s | авто не стало на місце за 2 хв |
| [CashCode] Starting payment session. Target amount: N | початок оплати готівкою; N у копійках |
| [CashCode] Bill Credited. Value: N. | купюру N грн зараховано |
| [B-POS]: Purchase : { AMOUNT: N } | запит оплати на терміналі; N у копійках |
| [CARD READER] Card detected: … | прикладено картку лояльності |
| [SETTLEMENT] catch-up DONE RC=0 … | Z-звіт термінала виконано |
| [MQTT Service] Subscribed to … | звʼязок із сервером встановлено |
| [MQTT Service] Connection error | немає звʼязку із сервером |

## Повний цикл мийки з журналом

Приклад. Час подій, ціна 400 грн, код 000111 і привідкриття X = 318 с, Y = 4 с взято з журналу мийки за 01.11.2026. Тривалості заводські: код і підтвердження 0,5 с, ворота 2 с, затримка «Робот вільний» 15 с. Дату й рівень запису на початку рядків пропущено, «…» замінює службові частини.

| Час | Подія | Реле й смуга стану |
|---|---|---|
| 11:31:26 | Клієнт обрав програму 400 грн, спосіб «Готівка» | смуга «Робот вільний» |
| 11:31:35 і 11:31:39 | Дві купюри по 200 грн; оплату зараховано | смуга «Робот вільний» |
| 11:31:40 | Програма в черзі й одразу на запуску | реле 1, 2, 3 на 0,5 с; 8 на 2 с; смуга «Робот запускається» |
| 11:31:58 | Авто стало на червоний сигнал (In3) | смуга «Робот запускається» |
| 11:32:03 | In3 протримався 5 с: підтвердження; робот почав мийку (In2); закриття вʼїзду | реле 7 на 0,5 с; 11 на 2 с; смуга «Робот зайнятий» |
| 11:37:23 | Привідкриття: відкрити вʼїзд (X = 318 с після кінця імпульсу 11) | реле 8 на 2 с; смуга «Робот зайнятий» |
| 11:37:29 | Стоп вʼїзду (Y = 4 с після кінця імпульсу 8) | реле 10 на 2 с; смуга «Робот зайнятий» |
| 11:40:01 | Мийку закінчено (спад In2): виїзд; черга порожня, закрити вʼїзд | реле 9 на 2 с; через 0,5 с 11 на 2 с; смуга «Світлофор стоп» |
| 11:40:02 | Робот зняв сигнал «світлофор стоп», входи 0000 | смуга «Світлофор стоп» до кінця затримки 15 с |
| 11:40:17 | Минуло 15 с | смуга «Робот вільний» |

Ті самі кроки без часу: [Цикл мийки](tsykl-myiky.md).

### Журнал пульта за цей цикл

```text
11:31:26.965 [CHILD billAcceptor]: [CashCode] Starting payment session. Target amount: 40000
11:31:35.297 [CHILD billAcceptor]: [CashCode] Bill Credited. Value: 200.
11:31:39.884 [CHILD billAcceptor]: [CashCode] Bill Credited. Value: 200.
11:31:40.523 [QUEUE MANAGER] Program added. Queue length: 1/2
11:31:40.523 [QUEUE MANAGER] Executing program …
11:31:40.525 [CHILD rele]: [RELE SERVICE] Queue state synced. Has items: true
11:31:40.525 [CHILD rele]: [RELE SERVICE] Starting program with output mask: 7 and gate config: { … }
11:31:40.525 [CHILD rele]: [RELE SERVICE] Pulse on 135: 7/500ms, 128/2000ms
11:31:41.025 [CHILD rele]: [RELE SERVICE] Pulse off 7, outputs now 128
11:31:41.025 [CHILD rele]: [RELE SERVICE] Waiting for stable TRAFFIC_LIGHT_STOP (5s)...
11:31:42.525 [CHILD rele]: [RELE SERVICE] Pulse off 128, outputs now 0
11:31:58.058 [CHILD rele]: [RELE SERVICE] data received: { …, inputs: '0100', … }
11:31:58.058 [CHILD rele]: [RELE SERVICE] Signal detected. Starting 5s timer...
11:32:03.058 [CHILD rele]: [RELE SERVICE] Signal held for 5s! Proceeding.
11:32:03.058 [CHILD rele]: [RELE SERVICE] Pulse on 64: 64/500ms
11:32:03.419 [CHILD rele]: [RELE SERVICE] data received: { …, inputs: '0110', … }
11:32:03.558 [CHILD rele]: [RELE SERVICE] Pulse off 64, outputs now 0
11:32:03.558 [CHILD rele]: [RELE SERVICE] Car is in place. Pulsing CLOSE entry gate.
11:32:03.558 [CHILD rele]: [RELE SERVICE] Pulse on 1024: 1024/2000ms
11:32:05.558 [CHILD rele]: [RELE SERVICE] Pulse off 1024, outputs now 0
11:32:05.558 [CHILD rele]: [RELE SERVICE] Scheduling partial gate open in 318s...
11:32:05.559 [QUEUE MANAGER] Program successfully initiated. Removed from queue.
11:32:05.560 [CHILD rele]: [RELE SERVICE] Queue state synced. Has items: false
11:37:23.558 [CHILD rele]: [RELE SERVICE] Timer X finished. Pulsing OPEN entry gate.
11:37:23.558 [CHILD rele]: [RELE SERVICE] Pulse on 128: 128/2000ms
11:37:25.558 [CHILD rele]: [RELE SERVICE] Pulse off 128, outputs now 0
11:37:25.558 [CHILD rele]: [RELE SERVICE] Scheduling STOP gate in 4s...
11:37:29.558 [CHILD rele]: [RELE SERVICE] Timer Y finished. Pulsing STOP entry gate.
11:37:29.558 [CHILD rele]: [RELE SERVICE] Pulse on 512: 512/2000ms
11:37:31.558 [CHILD rele]: [RELE SERVICE] Pulse off 512, outputs now 0
11:40:01.786 [CHILD rele]: [RELE SERVICE] data received: { …, inputs: '0100', … }
11:40:01.786 [CHILD rele]: [RELE SERVICE] Power loss detected IN2. Triggering open exit gate.
11:40:01.786 [CHILD rele]: [RELE SERVICE] Pulse on 256: 256/2000ms
11:40:02.286 [CHILD rele]: [RELE SERVICE] Queue is empty. Closing/keeping closed entry gate...
11:40:02.286 [CHILD rele]: [RELE SERVICE] Pulse on 1024: 1024/2000ms
11:40:02.744 [CHILD rele]: [RELE SERVICE] data received: { …, inputs: '0000', … }
11:40:02.744 [CHILD rele]: [RELE SERVICE] IN2 dropped. Delaying '0000' UI status for 15000ms...
11:40:03.786 [CHILD rele]: [RELE SERVICE] Pulse off 256, outputs now 1024
11:40:04.286 [CHILD rele]: [RELE SERVICE] Pulse off 1024, outputs now 0
11:40:17.744 [CHILD rele]: [RELE SERVICE] Delay finished. Emitting synthesized "0000" status.
```

## Розбір рядків «Pulse on N»

| Рядок журналу | Розбір | Що відбулося |
|---|---|---|
| Pulse on 135: 7/500ms, 128/2000ms | 135 = 128 + 4 + 2 + 1: реле 8 і реле 1, 2, 3; код 7 = 000111 | запуск програми з кодом 000111 і відкриття вʼїзду одним імпульсом |
| Pulse on 154: 26/500ms, 128/2000ms | 154 = 128 + 16 + 8 + 2: реле 8 і реле 2, 4, 5; код 26 = 011010 | запуск програми з кодом 011010 і відкриття вʼїзду |
| Pulse on 26: 26/500ms | 26 = 16 + 8 + 2: реле 2, 4, 5 | запуск програми, коли вʼїзд уже відкрито пультом після попередньої мийки |
| Pulse on 64: 64/500ms | 64: реле 7 | підтвердження програми |
| Pulse on 1024: 1024/2000ms | 1024: реле 11 | закриття вʼїзду |
| Pulse off 256, outputs now 1024 | реле 9 вимкнулось; реле 11 ще ввімкнене | імпульси виїзду й закриття вʼїзду перекриваються |

Число після «Pulse on» дорівнює сумі чисел реле з таблиці [номерів реле в журналі](syhnaly-i-kody.md#номери-реле-в-журналі). Після двокрапки: сума чисел реле кожної групи й тривалість її імпульсу, мс.
