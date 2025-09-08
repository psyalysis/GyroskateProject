SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

TRICK_THRESHOLD = 300
LAND_THRESHOLD = 40
MAX_AIR_TIME = 2
MIN_AIR_TIME = 0.6

FLIP_LANDED_THRESHOLD = 35
SHUV_LANDED_THRESHOLD = 25

SOUND_VOLUME = 0.2

COLOR_SCHEME = {
    # Core UI
    "Background": (13, 13, 13),        # Main background
    "Panel": (26, 26, 26),             # Menus, overlays
    "PanelSecondary": (46, 46, 46),    # Hover states, sub-panels

    # Text
    "TextPrimary": (242, 242, 242),    # Main readable text
    "TextSecondary": (224, 224, 224),  # Muted/secondary text
    "TextDisabled": (122, 122, 122),   # Inactive or disabled text

    # Actions / Highlights
    "ButtonPrimary": (211, 47, 47),    # Default action button
    "ButtonHover": (255, 59, 59),      # Hover/active highlight
    "ButtonSuccess": (47, 211, 122),    # Success button
    "ButtonDanger": (183, 28, 28),     # Critical/danger button (delete, quit, etc.)

    # Feedback
    "Warning": (90, 62, 54),           # Rusty tones for caution/wear
    "Divider": (46, 46, 46),           # Lines, separators, borders
}