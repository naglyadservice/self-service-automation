# Налаштування пульта

- Пристрій: N-ROBOT
- Для кого: монтажник
- Редакція: 2026-11-23
- Сторінка: https://naglyad.com/dokumentatsiia/n-robot/nalashtuvannia

| Параметр | Значення |
|---|---|
| Файл | ~/.config/auto-wash/config.json користувача, під яким працює пульт |
| Розділи файлу | appConfig (rele, mqtt, billAcceptor, bpos, cardReader), programs, carWashGuide |
| Зміна у файлі | закрити пульт, змінити файл, зберегти, запустити пульт |
| Зміна з сервера | appConfig: rele, billAcceptor, bpos, cardReader, supportPhoneNumber, mqtt (крім baseTopicPath); перелік програм; команда перезапуску пульта із затримкою до 60 с. carWashGuide змінюється лише у файлі |
| Коли діє | mqtt одразу, з повторним підключенням; rele, billAcceptor, bpos, cardReader після перезапуску пульта; перелік програм на екрані після перезапуску пульта, запуск програми із сервера бере новий перелік одразу |

Нижче на цій сторінці: [перелік параметрів](#параметри-файлу-налаштувань) і повний [приклад файлу](#приклад-файлу-налаштувань).

## Розділ appConfig.rele

| Параметр | Заводське значення | Опис |
|---|---|---|
| port | COM4 | порт плати реле; замінити на /dev/ttyUSBn (встановлення, крок 7) |
| pulseDurationMs | 500 | імпульс коду й підтвердження, мс |
| gatePulseDurationMs | 2000 | імпульс кожної команди воріт, мс |
| freeDelayMs | 15000 | затримка напису «Робот вільний» після мийки, мс |
| washStartTimeoutMinutes | 2 | очікування In3 після коду, хв |
| codes.programConfirm | 1000000 | реле 7 |
| codes.openEntryGate | 10000000 | реле 8 |
| codes.openExitGate | 100000000 | реле 9 |
| codes.stopEntryOpenGate | 1000000000 | реле 10 |
| codes.closeEntryGate | 10000000000 | реле 11 |

Що вмикає кожне реле й як код програми розкладається на реле 1-6: [Сигнали й коди програм](syhnaly-i-kody.md).

## Розділ appConfig.mqtt

| Параметр | Опис |
|---|---|
| url | адреса брокера сервера |
| port | порт брокера |
| username | логін пульта на брокері |
| password | пароль пульта на брокері |
| deviceId | ідентифікатор пульта на сервері |
| baseTopicPath | змінюється лише у файлі |

Значення всіх параметрів розділу `mqtt` видає адміністратор сервера.

## Параметри програми

| Параметр | Опис | Що бачить клієнт |
|---|---|---|
| id | ідентифікатор програми | не показується |
| title | назва на екрані | назва на картці й у рядку «Обрана послуга» |
| price | ціна в копійках | ціна, гривні (значення в копійках, поділене на 100) |
| durationSeconds | тривалість, с; для часу очікування на екрані | «Час мийки: N хв»; основа часу очікування |
| code | код програми, 6 розрядів | не показується; код для контролера робота |
| gate | привідкриття вʼїзду | не показується |
| description.text | опис на екрані | опис на картці |
| description.points | пункти опису | пункти опису на картці |

Заводський перелік містить одну програму «Вода під тиском» (3 грн, 2 хв, код 000001, без привідкриття). Перелік програм мийки задається у файлі налаштувань або із сервера. Параметри привідкриття (`gate`): [Привідкриття вʼїзду](tsykl-myiky.md#привідкриття-вʼїзду).

## Порти пристроїв оплати

| Параметр | Заводське значення | Опис |
|---|---|---|
| appConfig.billAcceptor.port | COM3 | порт купюроприймача; на Linux /dev/ttyUSBn |
| appConfig.bpos.port | COM5 | порт платіжного термінала; на Linux /dev/ttyUSBn |
| appConfig.bpos.baudRate | 9600 | швидкість порту термінала, біт/с |
| appConfig.cardReader.port | COM6 | порт зчитувача карток лояльності; на Linux /dev/ttyUSBn |

Номер ttyUSB кожного пристрою визначається так само, як для плати реле ([перевірка після монтажу](perevirka-pislia-montazhu.md), кроки 2-3). Пристрій із неправильним портом не підключається, у журналі «Reconnect attempt failed».

## Параметри файлу налаштувань

| Параметр | Заводське значення | Опис |
|---|---|---|
| appConfig.rele.* | розділ appConfig.rele | плата реле, імпульси, затримки, коди реле 7-11 |
| appConfig.mqtt.* | видає адміністратор | звʼязок із сервером, розділ appConfig.mqtt |
| appConfig.billAcceptor.port | COM3 | порт купюроприймача |
| appConfig.billAcceptor.protocol | ccnet | протокол купюроприймача; не змінювати |
| appConfig.bpos.port | COM5 | порт платіжного термінала |
| appConfig.bpos.baudRate | 9600 | швидкість порту термінала, біт/с |
| appConfig.cardReader.port | COM6 | порт зчитувача карток лояльності |
| appConfig.supportPhoneNumber | +38 000 000 100 | службовий параметр; не змінювати |
| programs[] | одна програма «Вода під тиском» | перелік програм, «Параметри програми» |
| carWashGuide.preWash | стартові екрани | екран «Підготовка до миття»: title, steps[].text, steps[].conditions |
| carWashGuide.entryRules | стартові екрани | екран «Інструкція з використання» |
| carWashGuide.safetyInstructions.important | стартові екрани | екран «Важливо памʼятати»: title, points |
| carWashGuide.safetyInstructions.forbidden | «Заборонено» | службовий розділ; не змінювати |
| appConfigState | lastUpdate | час останньої зміни налаштувань; веде пульт |
| programsState | lastUpdate | час останньої зміни програм; веде пульт |
| billAcceptorState | lastEncashmentBillCount | лічильник купюр після інкасації; веде пульт |
| posTerminalState | lastSettlementDate | час останнього Z-звіту термінала; веде пульт |
| releState | exitGateOwed | запис про авто в боксі для виїзду після перезапуску; веде пульт |

Зміни із сервера пульт записує в той самий файл.

## Приклад файлу налаштувань

Приклад для Linux з чотирма USB-перетворювачами. Значення заводські, крім портів і програми. Ціну, код і привідкриття програми взято з журналу мийки за 01.11.2026; тривалість умовна. Значення розділу `mqtt` видає адміністратор сервера; тут вони замінені описом у кутових дужках.

```text
{
  "appConfig": {
    "billAcceptor": { "protocol": "ccnet", "port": "/dev/ttyUSB2" },
    "bpos": { "port": "/dev/ttyUSB3", "baudRate": 9600 },
    "cardReader": { "port": "/dev/ttyUSB0" },
    "rele": {
      "port": "/dev/ttyUSB1",
      "pulseDurationMs": 500,
      "gatePulseDurationMs": 2000,
      "freeDelayMs": 15000,
      "washStartTimeoutMinutes": 2,
      "codes": {
        "openEntryGate": "10000000",
        "closeEntryGate": "10000000000",
        "stopEntryOpenGate": "1000000000",
        "openExitGate": "100000000",
        "programConfirm": "1000000"
      }
    },
    "supportPhoneNumber": "+38 000 000 100",
    "mqtt": {
      "url": "<адреса брокера>",
      "port": 1883,
      "username": "<логін пульта>",
      "password": "<пароль пульта>",
      "deviceId": "<ідентифікатор пульта>",
      "baseTopicPath": "<префікс сервера>"
    }
  },
  "programs": [
    {
      "id": "standard",
      "title": "Стандарт",
      "price": 40000,
      "durationSeconds": 480,
      "code": "000111",
      "gate": {
        "enable": true,
        "entryGateOpenAfterWashStartSeconds": 318,
        "entryGateStopAfterOpenSeconds": 4
      },
      "description": { "text": "Опис програми", "points": ["Піна", "Миття", "Сушка"] }
    }
  ],
  "carWashGuide": {
    "preWash": {
      "title": "Підготовка до миття",
      "steps": [
        { "text": "Закрийте всі вікна та люк" },
        { "text": "Не рекомендується миття автомобіля:", "conditions": ["з несправним люком."] }
      ]
    },
    "entryRules": {
      "title": "Інструкція з використання",
      "steps": [
        { "text": "Заїзд у бокс дозволено лише на зелений сигнал світлофора." },
        { "text": "Рухайтесь прямо, зупиніть автомобіль на червоний сигнал світлофора." }
      ]
    },
    "safetyInstructions": {
      "forbidden": { "title": "Заборонено", "points": ["Залишати в автомобілі людей або тварин"] },
      "important": { "title": "Важливо пам'ятати", "points": ["Не покидайте мийний бокс під час процесу миття"] }
    }
  },
  "appConfigState": { "lastUpdate": null },
  "billAcceptorState": { "lastEncashmentBillCount": null },
  "posTerminalState": { "lastSettlementDate": null },
  "programsState": { "lastUpdate": null },
  "releState": { "exitGateOwed": null }
}
```

- Розділи appConfigState, billAcceptorState, posTerminalState, programsState, releState пульт веде сам. Вручну їх не змінювати.
- Значення 40000 у price означає 400 грн.
- Перед зміною файлу пульт закрити, після зміни запустити.
