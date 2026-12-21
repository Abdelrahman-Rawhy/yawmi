#!/bin/bash
# Installs an old build, lets the background job run, and checks that the phone ends up on the new release with its reminders.
set -e
P=com.rawhy.onething; WANT=$1
adb wait-for-device; adb shell settings put global hide_error_dialogs 1
adb install -r Old.apk
adb shell pm grant $P android.permission.POST_NOTIFICATIONS
adb shell appops set $P REQUEST_INSTALL_PACKAGES allow
adb shell am start -W -n $P/.MainActivity; sleep 20
B=$(adb shell dumpsys alarm | grep -c "$P" || true); echo "alarm lines before: $B"
adb shell input keyevent 3; sleep 3
code(){ adb shell dumpsys package $P | grep -oE 'versionCode=[0-9]+' | head -1 | cut -d= -f2; }
echo "build before: $(code)"
adb shell cmd jobscheduler run -f $P 7401 || true
for i in $(seq 1 24); do [ "$(code)" = "$WANT" ] && break; sleep 5; done
echo "build after: $(code), wanted $WANT"; sleep 5
A=$(adb shell dumpsys alarm | grep -c "$P" || true); echo "alarm lines after: $A"
adb logcat -d | grep -iE 'OneUpdate|PackageInstaller.*onething|FATAL' | tail -10 || true
[ "$(code)" = "$WANT" ] || { adb shell dumpsys notification --noredact | grep -A3 -i 'update ready' || true; exit 1; }
[ "$A" -gt 5 ] || { echo 'Reminders were lost in the update'; exit 1; }
