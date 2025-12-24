# Mobile testing and GitHub publish

This project is a pygame app. These notes help you run and prepare a mobile-optimized release and push the current branch to GitHub.

## Run locally as mobile (windowed)

- Quick test (windowed mobile-like resolution):

```bash
python run_mobile_windowed.py
```

- Force the app to run in mobile mode (uses fullscreen/scaled if available):

```bash
FORCE_MOBILE=1 python main.py
```

On Windows PowerShell use:

```powershell
$Env:FORCE_MOBILE = "1"; python main.py
```

## What I changed to improve mobile testing

- Added `mobile_config.py` with default viewport, UI scale and `TARGET_FPS`.
- `main.py` honors `FORCE_MOBILE` env var and falls back to `DEFAULT_MOBILE_VIEWPORT` when `display.Info()` is not available.
- Added `run_mobile_windowed.py` helper to open a mobile-sized window.

## Simple GitHub push steps

Run these commands from repo root:

```bash
git checkout -b mobile-optimizations
git add .
git commit -m "Mobile: add config, runner and testing docs"
git push origin mobile-optimizations
```

If you want, I can create a small GitHub Actions workflow to run linting and basic checks on push.

## Next recommended tasks before publishing

- Test on real Android device (via Termux or buildozer / p4a) or an emulator.
- Reduce audio sample sizes and use compressed assets for mobile.
- Optionally implement sprite batching or partial redraws to reduce CPU usage.

***
If you want, I can open a PR file template and create the GitHub Actions workflow now.
