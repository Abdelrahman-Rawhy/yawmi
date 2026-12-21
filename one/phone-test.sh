#!/bin/bash
# Installs the APK, opens it, checks that it runs and that reminders are really scheduled with Android.
set -e
P=com.rawhy.onething
adb root || true; sleep 3; adb wait-for-device
adb shell setprop persist.sys.timezone Africa/Cairo || true
adb install -r OneThing.apk
adb shell pm grant $P android.permission.POST_NOTIFICATIONS
adb logcat -c
adb shell am start -W -n $P/.MainActivity
sleep 25
adb exec-out screencap -p > s1.png
adb shell pidof $P || { adb logcat -d | grep -A30 'FATAL EXCEPTION' ; exit 1; }
adb logcat -d | grep -iE 'Capacitor/Console|FATAL|reminders' | tail -20 || true
N=$(adb shell dumpsys alarm | grep -c "$P" || true); echo "alarm lines: $N"
adb shell dumpsys alarm | grep -B1 -A4 "$P" | head -20 || true
adb shell input tap 540 1160; sleep 2; adb shell input text 'Stroke%sassignment'; adb shell input keyevent 66; sleep 4
adb exec-out screencap -p > s2.png
python3 - <<'PY' || true
import subprocess
subprocess.run('pip install -q pillow',shell=True)
from PIL import Image;import base64,io
I=[Image.open(f).convert('RGB').resize((324,720)) for f in('s1.png','s2.png')];c=Image.new('RGB',(658,720));c.paste(I[0],(0,0));c.paste(I[1],(334,0));b=io.BytesIO();c.save(b,'JPEG',quality=55)
d=base64.b64encode(b.getvalue()).decode()
for i in range(0,len(d),1000):print('IMG '+d[i:i+1000])
PY
[ "$N" -gt 5 ] || { echo 'No reminders were scheduled'; exit 1; }
