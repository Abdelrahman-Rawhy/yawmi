#!/bin/bash
P=com.rawhy.onething
adb root || true; sleep 3; adb wait-for-device
pip install -q --break-system-packages websocket-client || pip install -q websocket-client
adb install -r OneThing.apk; adb logcat -c
for n in 1 2 3; do echo "### open $n"; adb shell am start -W -n $P/.MainActivity | tail -2; sleep 20; python3 diag.py; adb shell am force-stop $P; sleep 2; done
echo "### console"; adb logcat -d | grep -iE 'chromium|Capacitor' | grep -iE 'console|error|refused|CORS|cleartext' | tail -40
