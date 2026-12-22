#!/bin/bash
# Installs the APK, opens it, checks that it runs and that reminders are really scheduled with Android.
set -e
P=com.rawhy.onething
adb root || true; sleep 3; adb wait-for-device
adb shell setprop persist.sys.timezone Africa/Cairo || true
adb shell settings put global hide_error_dialogs 1
# update test: the released app, with the page inside it, must get the page on main by itself
look(){ adb shell uiautomator dump /sdcard/u.xml >/dev/null 2>&1 || true; sleep 3; adb shell uiautomator dump /sdcard/u.xml >/dev/null 2>&1 || true; adb shell cat /sdcard/u.xml > u.xml || true; }
WANT=$(grep -oE '[0-9]+' version.json | head -1)
if curl -sfL -o old.apk https://github.com/Abdelrahman-Rawhy/yawmi/releases/download/one-thing/OneThing.apk && adb install -r old.apk; then
 for i in 1 2 3 4; do adb shell am force-stop $P; adb shell am start -W -n $P/.MainActivity >/dev/null; sleep 25; look
 XY=$(grep -oE '(text|content-desc)="Settings"[^>]*bounds="[^"]*"' u.xml | head -1 | grep -oE '\[[0-9]+,[0-9]+\]' | tr -d '[]' | tr ',\n' '  ' || true); echo "open $i, settings button: $XY"
 if [ -n "$XY" ]; then set -- $XY; adb shell input tap $((($1+$3)/2)) $((($2+$4)/2)); sleep 3; look; fi
 grep -oE 'text="Version[^"]*"|text="You have[^"]*"' u.xml || true; grep -q "text=\"Version $WANT" u.xml && { echo "UPDATE OK: old app now runs version $WANT"; break; }; done
 adb uninstall $P || true
fi
adb install -r OneThing.apk
adb shell pm grant $P android.permission.POST_NOTIFICATIONS
adb shell pm grant $P android.permission.ACCESS_COARSE_LOCATION
adb shell settings put secure location_mode 3; adb emu geo fix 29.9187 31.2001 || true
adb logcat -c
adb shell am start -W -n $P/.MainActivity
sleep 25
adb exec-out screencap -p > s1.png
adb shell pidof $P || { adb logcat -d | grep -A30 'FATAL EXCEPTION' ; exit 1; }
adb logcat -d | grep -iE 'Capacitor/Console|FATAL|reminders' | tail -20 || true
N=$(adb shell dumpsys alarm | grep -c "$P" || true); echo "alarm lines: $N"
adb shell dumpsys alarm | grep -B1 -A4 "$P" | head -20 || true
# in the 45 minutes after a prayer starts, the app asks to pray first and holds sessions
ui(){ adb shell uiautomator dump /sdcard/u.xml >/dev/null 2>&1 || true; adb shell cat /sdcard/u.xml > u.xml || true; }
press(){ ui; set -- $(grep -oE "(text|content-desc)=\"$1[^>]*bounds=\"[^\"]*\"" u.xml | head -1 | grep -oE '\[[0-9]+,[0-9]+\]' | tr -d '[]' | tr ',\n' '  '); if [ -n "$4" ]; then adb shell input tap $((($1+$3)/2)) $((($2+$4)/2)); else echo "not on screen"; fi; sleep 2; }
ui; sleep 3; ui; if grep -q 'text="I prayed"' u.xml; then press 'I prayed'; fi
for i in 1 2 3; do adb shell input tap 540 1110; sleep 3; adb shell input text 'Stroke%sassignment'; sleep 1; adb shell input keyevent 66; sleep 5
adb shell uiautomator dump /sdcard/u.xml >/dev/null 2>&1 || true; adb shell cat /sdcard/u.xml | grep -q 'text="Start"' && break; done
adb exec-out screencap -p > s2.png
# the place: pretend the phone is in Alexandria, pause the session, open History and tap the place row
adb shell cmd location set-location-enabled true || true
adb shell appops set com.android.shell android:mock_location allow || true
for p in network fused gps; do adb shell cmd location providers add-test-provider $p || true; adb shell cmd location providers set-test-provider-enabled $p true || true; done
spot(){ for p in network fused gps; do adb shell cmd location providers set-test-provider-location $p --location 31.2001,29.9187 --accuracy 50 >/dev/null 2>&1 || true; done; }
press 'Settings'; press 'Prayer times for'; for i in 1 2 3 4 5 6 7 8; do spot; sleep 2; done
ui; echo "PLACE: $(grep -oE 'text="(Prayer times for|Finding|Location is|Could not|Tap to update)[^"]*"' u.xml | tr '\n' ' ')"
adb shell dumpsys location | grep -i onething | head -5 || true
adb exec-out screencap -p > s1.png; python3 - <<'PY' || true
from PIL import Image;import base64,io
b=io.BytesIO();Image.open('s1.png').convert('RGB').resize((324,720)).save(b,'JPEG',quality=60);d=base64.b64encode(b.getvalue()).decode()
for i in range(0,len(d),1000):print('IM2 '+d[i:i+1000])
PY
adb shell input keyevent 4; sleep 2
# the stopwatch: start it, leave the app, kill it, and check that the notification bar counts up
adb shell input keyevent 4; sleep 2; press 'Stopwatch'; press 'Start'; sleep 4
adb shell input keyevent 3; sleep 1; adb shell am kill $P; sleep 6
adb shell cmd statusbar expand-notifications; sleep 3; adb exec-out screencap -p > s4.png
adb shell dumpsys notification --noredact > n.txt || true
UP=$(grep -c 'chronometerCountDown=Boolean (false)' n.txt || true); echo "stopwatch lines: $UP"; grep -iE 'chronometer' n.txt | head -6 || true
adb shell cmd statusbar collapse; sleep 1; adb shell am start -W -n $P/.MainActivity >/dev/null; sleep 10
ui; echo "STOPWATCH AFTER REOPEN: $(grep -oE 'text="[^"]+"' u.xml | tr '\n' ' ')"
press 'Pause'; press 'Reset'; press '25 min'
# start a session, leave the app, kill it, and look for the countdown in the notification bar
for i in 1 2 3 4; do adb shell uiautomator dump /sdcard/u.xml >/dev/null 2>&1 || true; adb shell cat /sdcard/u.xml > u.xml || true
Y=$(grep -oE 'text="Start"[^>]*bounds="[^"]*"' u.xml | head -1 | grep -oE '[0-9]+' | tail -4 | tr '\n' ' ' || true); [ -n "$Y" ] && break; sleep 3; done
grep -oE 'text="[^"]+"' u.xml | head -20 || true
echo "Start button: $Y"; set -- $Y; if [ -n "$4" ]; then adb shell input tap $((($1+$3)/2)) $((($2+$4)/2)); fi; sleep 4
adb exec-out screencap -p > s2.png
adb logcat -d | grep -iE 'Capacitor/Console|LiveTimer|timer ' | tail -8 || true
adb shell input keyevent 3; sleep 1; adb shell am kill $P; sleep 3
adb shell cmd statusbar expand-notifications; sleep 3; adb exec-out screencap -p > s3.png
L=$(adb shell dumpsys notification --noredact | grep -c 'channel=live\|mId=.live' || true); echo "live timer lines: $L"
python3 - <<'PY' || true
import subprocess
subprocess.run('pip install -q --break-system-packages pillow',shell=True)
import site,sys;sys.path.append(site.getusersitepackages())
from PIL import Image;import base64,io
I=[Image.open(f).convert('RGB').resize((324,720)) for f in('s4.png','s2.png','s3.png')];c=Image.new('RGB',(992,720));c.paste(I[0],(0,0));c.paste(I[1],(334,0));c.paste(I[2],(668,0));b=io.BytesIO();c.save(b,'JPEG',quality=55)
d=base64.b64encode(b.getvalue()).decode()
for i in range(0,len(d),1000):print('IMG '+d[i:i+1000])
PY
[ "$N" -gt 5 ] || { echo 'No reminders were scheduled'; exit 1; }
[ "$L" -gt 0 ] || { echo 'No countdown in the notification bar'; exit 1; }
[ "$UP" -gt 0 ] || { echo 'The stopwatch does not count up in the notification bar'; exit 1; }
