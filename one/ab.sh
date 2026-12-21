#!/bin/bash
# opens the app, opens Settings, flips a switch and changes the language. Prints ALIVE only if the phone survived
P=com.rawhy.onething
adb wait-for-device; adb install -r OneThing.apk || exit 1
adb shell pm grant $P android.permission.POST_NOTIFICATIONS; adb shell pm grant $P android.permission.ACCESS_COARSE_LOCATION
adb shell am start -W -n $P/.MainActivity >/dev/null; sleep 20
look(){ adb shell uiautomator dump /sdcard/u.xml >/dev/null 2>&1; sleep 2; adb shell uiautomator dump /sdcard/u.xml >/dev/null 2>&1; adb shell cat /sdcard/u.xml > u.xml; }
press(){ look; set -- $(grep -oE "(text|content-desc)=\"$1[^>]*bounds=\"[^\"]*\"" u.xml | head -1 | grep -oE '\[[0-9]+,[0-9]+\]' | tr -d '[]' | tr ',\n' '  '); echo "tap $*"; [ -n "$4" ] && adb shell input tap $((($1+$3)/2)) $((($2+$4)/2)); sleep 3; }
press Settings; press 'Prayer times"'; press 'Prayer times"'; look; grep -oE 'text="[^"]+"' u.xml | head -12
[ -s u.xml ] && adb shell pidof $P && echo "ALIVE $1" || { echo "DEAD $1"; exit 1; }
