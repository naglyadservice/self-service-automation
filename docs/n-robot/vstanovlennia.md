# Встановлення й автозапуск

- Пристрій: N-ROBOT
- Для кого: монтажник
- Редакція: 2026-11-23
- Сторінка: https://naglyad.com/dokumentatsiia/n-robot/vstanovlennia

## Порядок встановлення

1. Встановити пакет: `sudo dpkg -i <файл пакета>.deb`. Застосунок: `/usr/bin/auto-wash`. Перевстановлювати лише командою `dpkg -i` (Ubuntu Software пакет тієї самої версії не ставить).
2. Перевірити доступ до портів: `id -nG` містить `dialout`. Якщо ні: `sudo usermod -aG dialout $USER` і вийти з сеансу.
3. Створити теку журналу скрипту запуску: `mkdir -p ~/diag`.
4. Покласти [скрипт запуску](#скрипт-запуску-start-kiosksh) (start-kiosk.sh) у домашню теку, `~/start-kiosk.sh`, і зробити його виконуваним: `chmod 775 ~/start-kiosk.sh`.
5. Покласти [файл автозапуску](#файл-автозапуску) `~/.config/autostart/auto-wash.desktop`.
6. Запустити пульт один раз: він створює `~/.config/auto-wash/config.json` із заводськими значеннями. Закрити пульт.
7. Змінити `rele.port`: замість заводського `COM4` записати `/dev/ttyUSBn` плати реле ([перевірка після монтажу](perevirka-pislia-montazhu.md), кроки 2-3).
8. Записати порти пристроїв оплати: `appConfig.billAcceptor.port`, `appConfig.bpos.port`, `appConfig.cardReader.port` ([порти пристроїв оплати](nalashtuvannia.md#порти-пристроїв-оплати)).
9. Внести решту [налаштувань](nalashtuvannia.md), запустити пульт.

| Параметр | Значення |
|---|---|
| Номер збірки | у журналі, рядок «[DIAG] START … commit=…» |
| Автооновлення | немає; нова збірка ставиться пакетом вручну |
| Екземпляр | один; другий запуск закривається сам |
| Перезапуск після падіння | скрипт запуску (start-kiosk.sh) запускає пульт знову через 3 с; більше 5 падінь за 5 хв дають паузу 60 с |
| Вихід з кодом 0 | скрипт запуску (start-kiosk.sh) теж завершується |
| Журнал пульта | ~/.config/auto-wash/logs/main.log, до 10 МБ, попередній файл поруч |
| Журнал скрипту запуску | ~/diag/kiosk-supervise.log |
| Сторож вікна | повертає пульт на весь екран через 10 с після згортання |
| Вимкнути сторож | touch ~/.config/auto-wash/guard-off; увімкнути: rm ~/.config/auto-wash/guard-off |

## Скрипт запуску (start-kiosk.sh)

Зразок. Рядки xrandr і xinput обертають зображення й сенсор на 90° ліворуч; назву сенсора взяти з `xinput list`.

```text
#!/bin/bash

DISPLAY_OUTPUT=$(xrandr | grep " connected" | awk '{ print $1 }')

xrandr --output "$DISPLAY_OUTPUT" --rotate left

xinput set-prop "ILITEK Multi-Touch-V5000" "Coordinate Transformation Matrix" 0 -1 1 1 0 0 0 0 1
xinput set-prop "ILITEK Multi-Touch-V5000 Mouse" "Coordinate Transformation Matrix" 0 -1 1 1 0 0 0 0 1

LOG="$HOME/diag/kiosk-supervise.log"
exec 8>"$HOME/.config/auto-wash/supervise.lock"
if ! flock -n 8; then
  echo "$(date '+%F %T') another supervisor holds the lock, exit" >>"$LOG"
  exit 0
fi
export AUTO_WASH_SUPERVISED=1
starts=()
while :; do
  echo "$(date '+%F %T') start /usr/bin/auto-wash (supervisor pid $$)" >>"$LOG"
  /usr/bin/auto-wash 8>&-
  rc=$?
  echo "$(date '+%F %T') auto-wash exited rc=$rc" >>"$LOG"
  [ "$rc" -eq 0 ] && exit 0
  now=$(date +%s); recent=()
  for t in "${starts[@]}" "$now"; do [ $((now - t)) -lt 300 ] && recent+=("$t"); done
  starts=("${recent[@]}")
  if [ "${#starts[@]}" -gt 5 ]; then sleep 60; else sleep 3; fi
done
```

## Файл автозапуску

```text
[Desktop Entry]
Type=Application
Exec=/home/<користувач>/start-kiosk.sh
Hidden=false
NoDisplay=false
X-GNOME-Autostart-enabled=true
Name=auto wash
```
