# One Thing
A tiny app for finishing one thing a day. Separate from Yawmi, built by `.github/workflows/build-one.yml`.
Edit `web.html`, raise `V` there and `v` in `version.json`, then run `npm ci && python3 build.py` here.
Download: https://github.com/Abdelrahman-Rawhy/yawmi/releases/download/one-thing/OneThing.apk

The app downloads newer pages (`www/app.html`) by itself. It never installs APKs. After a change in `java/` or `native.py`, set `apk` in `version.json` to that build's number.

Tests (`tests/`, Python + Playwright): clone this repo to `/home/claude/yawmi`, copy `tests/*.py` to `/home/claude/one/`, copy `web.html` there as `index.html`, then run each file. No `FAIL` line means it passed. `t8` is the update test, `t9` the round clock, `t6` the keyboard and turning, `m` and `k` measure the motion frame by frame. In `t8`, the version numbers must match `V`. In the 45 minutes after a Cairo prayer, tests that start a session on Cairo time can fail, because the app holds sessions then.

Do not draw or animate the Settings switches with a tiled `radial-gradient` background: it crashed the virtual phone every time (page 9, Dec 21, 2026). The knob is a `::before` that moves with `transform`.

`t12.py` tests the stopwatch, `t13.py` the choices after finishing.

Motion tests: `t11.py` (keyboard shake: the bottom bar's space and the window size change at different moments on Android, so the page keeps its bottom space in `--sb`) and `smooth.py` (every screen, frame by frame; near the screen edges it can flag things that are fine). Try a new page on a virtual phone on a separate branch before pushing `version.json` to `main`: phones download it at once.
