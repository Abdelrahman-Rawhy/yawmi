# One Thing
A tiny app for finishing one thing a day. Separate from Yawmi, built by `.github/workflows/build-one.yml`.
Edit `web.html`, raise `V` there and `v` in `version.json`, then run `npm ci && python3 build.py` here.
Download: https://github.com/Abdelrahman-Rawhy/yawmi/releases/download/one-thing/OneThing.apk

The app downloads newer pages (`www/app.html`) by itself. It never installs APKs. After a change in `java/` or `native.py`, set `apk` in `version.json` to that build's number.
