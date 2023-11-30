#!/bin/bash
xset s noblank
xset s off
xset -dpms

sleep 2

unclutter -idle 0.5 -root &

sed -i 's/"exited_cleanly":false/"exited_cleanly":true/' /home/pi/.config/chromium/Default/Preferences
sed -i 's/"exit_type":"Crashed"/"exit_type":"Normal"/' /home/pi/.config/chromium/Default/Preferences

sleep 10
/usr/bin/chromium-browser --noerrdialogs --disable-infobars --window-position=1920,0 --kiosk http://127.0.0.1/anzeigerefresh.php &
#/usr/bin/chromium-browser --noerrdialogs --disable-infobars --kiosk http://127.0.0.1/anzeigerefresh.php &
sleep 4
#/usr/bin/chromium-browser --noerrdialogs --disable-infobars --user-data-dir=$(mktemp -d) --kiosk http://127.0.0.1/ &
/usr/bin/chromium-browser --noerrdialogs --disable-infobars --user-data-dir=$(mktemp -d) --kiosk http://127.0.0.1/ &

