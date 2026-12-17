# Naglyad - controllers and software for self-service businesses

**English** | [Українська](README.uk.md) | [Русский](README.ru.md)

Naglyad (NAGLYADSERVICE LLC, Ukraine, since 2020) designs and manufactures controller boards, firmware, cloud back office and apps for unattended businesses: vending machines, water vending machines, self-service car washes, laundromats, paid doors, parking lots and gated yards. One team builds the schematic, the board, the firmware, the server and the app.

This repository is a public catalog of our products with installation manuals: pinouts, wiring, commissioning, cloud settings and troubleshooting.

Website: https://naglyad.com/en

## Find what you need

| You are looking for | Our product | Product page | Manual |
|---|---|---|---|
| Vending machine controller, cashless and QR payment for vending | N-Pay board, N-VEND, N-SODA | [Vending](https://naglyad.com/en/vending) | [N-Pay](docs/n-pay/ohliad.md) |
| Water vending machine controller, water ATM electronics | N-AQUA on the Vendo PC-V2 board | [Water vending](https://naglyad.com/en/vodomat) | [Vendo PC-V2](docs/vendo.md) |
| Self-service car wash bay controller | Car wash bay controller, QR payment for the bay | [Car wash](https://naglyad.com/en/myika) | [Vendo PC-V2](docs/vendo.md) |
| Payment terminal for an automatic (rollover, robot) car wash | N-ROBOT | [Robot car wash](https://naglyad.com/myika/robot) | [N-ROBOT](docs/n-robot.md) |
| Laundromat controller, pay-per-wash by phone | NPC-WP-1x1 | [Laundromat](https://naglyad.com/en/pralnia) | - |
| Paid toilet door, paid shower, pay-per-use socket | Paid door kit | [Paid doors](https://naglyad.com/en/platni-dveri), [Paid shower](https://naglyad.com/en/platnyi-dush) | - |
| Paid parking system without a cashier | NAGLYAD PARK | [Parking](https://naglyad.com/en/park) | [N-GATE PRO](docs/n-gate-pro.md) |
| License plate recognition (ANPR / LPR) on your own cameras | N-LPR | [N-LPR](https://naglyad.com/en/lpr) | [Plates over LAN](docs/n-gate-pro/nomery-po-lan.md) |
| Open a barrier, gate or door from a phone, GSM gate opener | N-GATE MINI, STANDARD, PRO | [N-GATE](https://naglyad.com/en/n-gate) | [MINI](docs/n-gate-mini.md), [STANDARD](docs/n-gate-standard/ohliad.md), [PRO](docs/n-gate-pro.md) |
| Telemetry and back office for machines | NAGLYAD CLOUD | [Cloud](https://naglyad.com/en/cloud) | [Device page](docs/spilne/storinka-prystroiu.md) |
| QR payment straight to a bank account | N-Pay | [N-Pay](https://naglyad.com/en/n-pay) | [QR payment and receipts](docs/spilne/oplata-qr-i-kasa.md) |
| CRM for a repair shop or service center | KMIT | [KMIT](https://naglyad.com/en/kmit) | - |
| Gym and studio management software with turnstile | N-SPORT | [N-SPORT](https://naglyad.com/en/n-sport) | - |
| Coworking software with door access | Entryspot | [Entryspot](https://naglyad.com/en/entryspot) | - |
| ERP for vending and laundromat operators | Naglyad ERP | [erp.naglyad.com](https://erp.naglyad.com) | - |
| Power outage alert, remote meter reading | IHC Mayachok, Oblikator, N-SWITCH | [Power and water](https://naglyad.com/en/svitlo-i-voda) | [IHC Mayachok](docs/ihc-mayachok.md) |
| Custom controller board for your machine | Contract development | [Development](https://naglyad.com/en/rozrobka) | - |

## Vending machine controllers

- **N-Pay board** adds QR payment to an existing machine. It sits between the machine controller and the payment devices: it answers the machine instead of the bill acceptor, coin acceptor or card terminal and passes on the money paid by QR through the cloud together with the money from its own devices.
- **N-VEND** and **N-SODA** control the machine itself: snack, coffee, drink, lemonade and soda water machines.
- Payment: QR code in the customer's banking app, contactless card terminal (PayPass), bill acceptor, coin acceptor.
- Protocols and interfaces: pulse, ccTalk, CCNET, ICT, MDB, RS-232, RS-485, Modbus, Ethernet, Wi-Fi, 4G.
- A fiscal receipt is issued through a software cash register (Checkbox or Vchasno.Kasa) registered to the operator.
- Sales and machine state are visible in NAGLYAD CLOUD, firmware is updated remotely.

Manuals: [N-Pay board](docs/n-pay/ohliad.md), [bill acceptors](docs/obladnannia/kupiuropryimachi.md), [coin acceptors](docs/obladnannia/monetopryimachi.md), [bank terminals](docs/obladnannia/terminaly.md).

## Water vending machine controllers

- **Vendo PC-V2** (sold as N-AQUA for water and N-SODA for drinks) accepts money, switches pumps and valves, counts the dispensed volume and reports to NAGLYAD CLOUD.
- Supported builds: dispensing from mains water without reverse osmosis, reverse osmosis with a storage tank, reverse osmosis with a pressure tank.
- The board can run the reverse osmosis unit itself: pump and valves, membrane flushing on start, on stop and periodically, monitoring of water supply, pressure, antiscalant and filter life.
- The same board runs lemonade and soda water machines: water and syrups in portions, up to 8 products.
- The machine type is selected in the cloud settings, the hardware stays the same.
- The N-Pay board is an option for a water vending machine that keeps its own controller.

Manuals: [Vendo PC-V2](docs/vendo.md), [connectors and pinout](docs/vendo/roziemy-i-rozpinovka.md), [water vending machine wiring](docs/vendo/montazh-vodomat.md), [reverse osmosis](docs/vendo/osmos.md), [commissioning](docs/vendo/perevirka-zapusku.md).

## Self-service car wash controllers

- **Bay controller**: the driver pays at the bay by QR or cash, the bay starts, the receipt is issued by the software cash register. Either your existing controller stays and we add payment, or our controller runs the bay.
- **N-ROBOT** is a payment terminal for a rollover (portal, robot) car wash: cash, bank card, QR and loyalty card. It passes the program code to the robot controller, controls the entry and exit doors of the box and shows the robot state to the customer.
- Vacuum cleaners and interior cleaning posts connect to the same cloud account.
- Revenue of every bay is visible on the phone.

Manuals: [N-ROBOT](docs/n-robot.md), [N-ROBOT signals and program codes](docs/n-robot/syhnaly-i-kody.md), [Vendo PC-V2](docs/vendo.md).

## Laundromat controller

**NPC-WP-1x1** is a controller for a self-service laundry, one per washing machine or dryer. The customer pays from a phone, the machine switches on, the receipt is issued by the software cash register.

## Paid doors, toilets, showers and sockets

A person pays by QR, card or banknote and the lock releases the door: a public toilet, a storage room, a sports ground, a shower cabin. There is also a pay-per-time power socket. Revenue of every door or cabin is visible in the cloud account.

## Parking automation

- **NAGLYAD PARK** is a paid parking system without a cashier. The driver scans a QR at the entry, the barrier opens, parking time is counted from the entry. On the way out the driver pays from the phone by card, Apple Pay or Google Pay, the barrier rises and the receipt arrives on the phone.
- A camera records every car at entry and exit. An uninterruptible power supply is included in the kit.
- Kits: QR entry and exit; the same plus license plate recognition; ticket columns at entry with a pay station.
- Works with a barrier that is already installed or comes with ours.
- Scenarios: residential complex with free entry for residents and one-time QR for guests, shopping mall with free time granted by tenants, business center, truck parking with a queue from the phone and recognition of a truck with a trailer by two plates.
- **N-LPR** reads license plates from your own cameras on a server at the site, even without internet. It works with any IP camera with RTSP, reads two-row and three-row plates, all Ukrainian plate types and foreign plates, and sends the record with photo and time to the barrier controller, the parking back office or your software through a webhook and API.

## Gate, barrier and door access control (N-GATE)

Barriers, gates and doors open from the N-GATE app, from Telegram or by a phone call. Remote controls are not needed. The access database is stored in the controller itself, so entry works without internet.

| Model | Connectivity | Relays | Card readers | Power |
|---|---|---|---|---|
| N-GATE MINI v.1 / v.2 | Wi-Fi main, GSM backup, SIM inside | 1 | - | up to 30 V AC/DC, from the operator |
| N-GATE MINI WF | Wi-Fi only | 1 | - | up to 30 V AC/DC, from the operator |
| N-GATE STANDARD | GSM and Wi-Fi, SIM inside | 2 | 1 Wiegand port, isolated | 10-30 V AC or DC |
| N-GATE PRO | Ethernet and Wi-Fi | 4 | 2 isolated reader ports | 12 V DC |

- MINI fits inside the barrier or gate operator, is powered from it and stores up to 5 000 people with an event log.
- STANDARD serves up to 2 access points, has 4 isolated inputs and an IP66 enclosure.
- PRO controls barriers, gates, doors and turnstiles, accepts license plates over LAN and works from -20 to +60 °C.
- Used in apartment buildings, residential complexes, cottage communities, private houses, offices, malls, hotels and rented parking spaces.
- **Shelter doors**: the door opens automatically when an air raid alert is announced and closes after the all-clear.

Manuals: [N-GATE app and cloud](docs/n-gate/n-gate-i-cloud.md), [MINI](docs/n-gate-mini.md), [MINI WF](docs/n-gate-mini-wf.md), [STANDARD](docs/n-gate-standard/ohliad.md), [PRO](docs/n-gate-pro.md), [barrier and gate operators](docs/obladnannia/shlahbaumy-i-vorota.md), [electric locks and exit buttons](docs/obladnannia/elektrozamky.md).

## Cloud and software

- **NAGLYAD CLOUD** - one account for every machine: revenue and receipts for any day, cash in the bill acceptor and every collection, alerts about failures, remote change of prices, programs and firmware.
- **N-Pay** - the customer scans a QR with their banking app and the money goes from their account straight to yours, without intermediaries. Use cases: QR at the checkout, payment on a website through the API, invoices to companies, a free QR code generator.
- **KMIT** - software for a service center and repair shop: orders from intake to handover, receipts, repair statuses, stock, cash desk and technician payroll.
- **N-SPORT** - memberships, schedule, cash desk and turnstile in one program for a gym, studio or chain.
- **Entryspot** - booking of desks and rooms, memberships, online payment and door access by QR, card or PIN for a coworking space.
- **Naglyad ERP** - accounting for owners of machines and laundromats: locations, machines, revenue and cash collections, partner shares.

## Power and water metering

- **IHC Mayachok** plugs into a USB charger and writes to Telegram when the power goes off and comes back.
- **Oblikator** reads water, gas and electricity meters automatically.
- **N-SWITCH** restarts a router from the phone.

## Custom development

We design a board, firmware, server and app for your machine. Devices are updated remotely and can be supplied under your brand. Boards and software for the EU market are described at https://naglyad.com/en/evropa.

## FAQ

**Which controller do I need for a water vending machine?**
Vendo PC-V2 (N-AQUA) if you build a new machine or replace the controller. The N-Pay board if you keep the existing controller and only add QR payment.

**Can I add QR and card payment to a machine that only accepts cash?**
Yes. The N-Pay board connects between the machine controller and the bill or coin acceptor and works with pulse, ccTalk, CCNET and ICT devices and with a PayPass terminal.

**Does the equipment work without internet?**
N-GATE controllers keep the access database on board, so people enter without internet. N-LPR reads plates on a server at the site. Machines need a connection for QR payment and receipts: Wi-Fi, Ethernet or 4G.

**How is firmware updated?**
Remotely through NAGLYAD CLOUD when the board is online.

**Do you work with my bill acceptor, coin acceptor or bank terminal?**
See the compatibility manuals: [bill acceptors](docs/obladnannia/kupiuropryimachi.md), [coin acceptors](docs/obladnannia/monetopryimachi.md), [bank terminals](docs/obladnannia/terminaly.md).

## Manuals

All manuals are in the [docs](docs/README.md) folder. They are written in Ukrainian and are synced from https://naglyad.com/dokumentatsiia.

## Contact

https://naglyad.com

© NAGLYADSERVICE LLC. Texts may be quoted with a link to naglyad.com.
