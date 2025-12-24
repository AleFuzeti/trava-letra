"""Mobile configuration and helpers for Trava-Letra.

Place runtime mobile flags in environment:
- FORCE_MOBILE=1  -> force mobile layout/fullscreen

This file centralizes mobile defaults so screens can read scale factors.
"""

# Typical phone viewport sizes to test (width, height)
DEFAULT_MOBILE_VIEWPORT = (390, 844)

# Recommended UI scale multiplier for mobile (multiply base sizes)
UI_SCALE = 1.25

# Target FPS for mobile (lower can save battery)
TARGET_FPS = 45

# Whether to emulate touch events from mouse (useful for desktop testing)
EMULATE_TOUCH_FROM_MOUSE = True
