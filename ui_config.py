"""Shared layout, typography, and shape configuration for all DockPaste UI.

Use this file for dimensions and non-color styling across settings, tray menus,
the shelf, clips, context menus, previews, and notifications. Theme JSON files
provide colors only.
"""

import sys
from pathlib import Path

# Settings window geometry and typography.
WINDOW_TITLE = "Settings"
WINDOW_SIZE = (1000, 900)
WINDOW_MIN_SIZE = (900, 770)
ROOT_MARGINS = (12, 12, 12, 12)
ROOT_SPACING = 12
FONT_FAMILY = "Inter"
_BUNDLE_ROOT = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
FONT_FILE = _BUNDLE_ROOT / "assets" / "fonts" / "Inter-Variable.ttf"
APP_ICON_FILE = _BUNDLE_ROOT / "assets" / "app_icons" / "DockPaste.ico"

# Shared text metrics.
FONT = {
    "dialog_size": 13,
    "sidebar_size": 14,
    "sidebar_weight": 500,
    "page_title_size": 30,
    "page_title_weight": 700,
    "page_subtitle_size": 18,
    "page_subtitle_weight": 500,
    "setting_title_size": 20,
    "setting_title_weight": 400,
    "setting_description_size": 15,
    "setting_description_weight": 500,
    "control_size": 16,
    "control_weight": 500,
    "history_date_size": 20,
}

# Settings navigation, pages, and cards.
SIDEBAR_WIDTH = 260
SIDEBAR_PANEL_INSET = 8
SIDEBAR_PANEL_MARGINS = (SIDEBAR_PANEL_INSET,) * 4
SIDEBAR_PANEL_RADIUS = 16
SIDEBAR_SPACING = 4
SIDEBAR_PADDING = (18, 10)
NAV_ITEM_MARGINS = (2, 3, 2, 3)
NAV_ITEM_SIZE = (
    SIDEBAR_WIDTH - 2 * SIDEBAR_PANEL_INSET - 2 * SIDEBAR_PADDING[1] - 2 * NAV_ITEM_MARGINS[1],
    46,
)
NAV_ROW_MARGINS = (10, 0, 8, 0)
NAV_ROW_SPACING = 12
NAV_ICON_SIZE = 24
NAV_ICON_VIEWBOX_SIZE = 24
NAV_ICON_STROKE_WIDTH = 2
SETTING_FEATURE_ICON_SIZE = 25
SETTING_FEATURE_ICON_SPACING = 16
SETTING_FEATURE_ICON_STROKE_WIDTH = 1.8
NAV_ROW_INSET = (2, 1, -2, -1)
NAV_ROW_RADIUS = 8

PAGE_MARGINS = (30, 26, 30, 28)
PAGE_SPACING = 6
PAGE_DESCRIPTION_GAP = 16
# Keep settings content at a readable width on maximized displays.
SETTINGS_CONTENT_MAX_WIDTH = 1180
CARD_MARGINS = (16, 4, 16, 4)
CARD_ROW_SPACING = 0
CARD_RADIUS = 12
SETTING_ROW_MARGINS = (0, 11, 0, 11)
SETTING_ROW_SPACING = 18
SETTING_TEXT_SPACING = 3
SETTING_TEXT_MARGINS = (0, 0, 0, 0)
ROW_SEPARATOR_HEIGHT = 1
CONTROL_MIN_WIDTH = 150
CONTROL_RADIUS = 8
CONTROL_PADDING = (7, 10)
CONTROL_MIN_HEIGHT = 18
SUBTITLE_BOTTOM_PADDING = 2
SHELF_WIDTH_DECIMALS = 2
SHELF_WIDTH_STEP = 0.01

# Settings controls and feedback elements.
CLEAR_BUTTON_RADIUS = 8
CLEAR_BUTTON_PADDING = (8, 12)
CONFIRMATION_BUTTON_RADIUS = 7
CONFIRMATION_BUTTON_PADDING = (7, 14)
CONFIRMATION_BUTTON_WEIGHT = 500
SETTINGS_PANEL_BORDER_WIDTH = 1
SETTINGS_CARD_BORDER_WIDTH = 1
CONTROL_BORDER_WIDTH = 1
CONTROL_FOCUS_BORDER_WIDTH = 1
BUTTON_BORDER_WIDTH = 1

# Shared scrolling, switches, and dropdowns.
SCROLLBAR_WIDTH = 12
SCROLLBAR_MARGIN = (4, 3)
SCROLLBAR_HANDLE_MIN_HEIGHT = 36
SCROLLBAR_RADIUS = 6
SETTINGS_SCROLL_STEP = 28
HISTORY_RENDER_BATCH_SIZE = 3
HISTORY_RENDER_INTERVAL_MS = 8
HISTORY_RENDER_PAGE_SIZE = 32
HISTORY_DATE_VALUE_RIGHT_PADDING = 12

SWITCH_SIZE = (42, 24)
SWITCH_TRACK_RADIUS = 11
SWITCH_THUMB_SIZE = 18
SWITCH_THUMB_X = {"off": 3, "on": 21}
SWITCH_INSET = 1
SWITCH_BORDER_WIDTH = 1
SWITCH_ANIMATION_MS = 150

# Semantic settings navigation icon paths.
NAV_ICON_PATHS = {
    "general": (
        '<path d="M4 6h16M4 12h16M4 18h16"/>'
        '<circle cx="9" cy="6" r="2"/><circle cx="15" cy="12" r="2"/>'
        '<circle cx="8" cy="18" r="2"/>'
    ),
    "appearance": (
        '<path d="M12 3a9 9 0 1 0 0 18h1.4a2 2 0 0 0 1.4-3.4 '
        '1.7 1.7 0 0 1 1.2-2.9H18a3 3 0 0 0 3-3c0-4.8-4-8.7-9-8.7z"/>'
        '<circle cx="7.5" cy="11" r="1"/><circle cx="10" cy="7.5" r="1"/>'
        '<circle cx="15" cy="8" r="1"/>'
    ),
    "apps": (
        '<rect x="4" y="4" width="6" height="6" rx="1"/>'
        '<rect x="14" y="4" width="6" height="6" rx="1"/>'
        '<rect x="4" y="14" width="6" height="6" rx="1"/>'
        '<rect x="14" y="14" width="6" height="6" rx="1"/>'
    ),
    "history": (
        '<path d="M3 12a9 9 0 1 0 2.6-6.4L3 8"/><path d="M3 3v5h5"/>'
        '<path d="M12 7v5l3 2"/>'
    ),
    "support": (
        '<path d="M20.8 8.8c0 5.2-8.8 10.2-8.8 10.2S3.2 14 3.2 8.8A4.3 4.3 0 0 1 11 6.1l1 1.1 1-1.1a4.3 4.3 0 0 1 7.8 2.7z"/>'
    ),
    "about": (
        '<circle cx="12" cy="12" r="9"/><path d="M12 11v5"/>'
        '<path d="M12 8h.01" stroke-width="3"/>'
    ),
}

# Semantic line icons used beside individual settings and feature rows.
SETTING_FEATURE_ICON_PATHS = {
    "hover": '<path d="M5 3l13 10-6.5 1.1L9 20z"/>',
    "click": '<path d="M5 3l13 10-6.5 1.1L9 20z"/><path d="M17 3v4m-2-2h4"/>',
    "hide": '<path d="M4 4h16v16H4z"/><path d="m8 12 3 3 5-6"/>',
    "drag": '<path d="M12 3v18m-9-9h18"/><path d="m9 6 3-3 3 3m-6 12 3 3 3-3M6 9l-3 3 3 3m12-6 3 3-3 3"/>',
    "filter": '<path d="M4 5h16l-6.5 7.3v5.2l-3 1.5v-6.7z"/>',
    "tray": '<path d="M3 18h18v-5h-5l-2 2h-4l-2-2H3z"/><path d="M12 3v8m-3-3 3 3 3-3"/>',
    "startup": '<rect x="3" y="4" width="13" height="16" rx="2"/><path d="M10 12h10m-4-4 4 4-4 4"/>',
    "text": '<path d="M4 6h16M4 11h16M4 16h10"/><path d="M17 15v5m-2-2.5h4"/>',
    "image": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m4 17 5-5 4 4 3-3 4 4"/>',
    "image_skip": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m4 17 5-5 4 4m3-2 3 3M16 7l4 4m0-4-4 4"/>',
    "warning": '<path d="m12 3 9 17H3z"/><path d="M12 9v4m0 3h.01"/>',
    "index": '<path d="M4 6h2M4 12h2M4 18h2M10 6h10M10 12h10M10 18h10"/>',
    "palette": '<path d="M12 3a9 9 0 1 0 0 18h1.4a2 2 0 0 0 1.4-3.4 1.7 1.7 0 0 1 1.2-2.9H18a3 3 0 0 0 3-3c0-4.8-4-8.7-9-8.7z"/><circle cx="7.5" cy="11" r="1"/><circle cx="10" cy="7.5" r="1"/><circle cx="15" cy="8" r="1"/>',
    "keyboard": '<rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="M6 9h.01M9 9h.01M12 9h.01M15 9h.01M18 9h.01M6 12h.01M9 12h.01M12 12h.01M15 12h.01M18 12h.01M8 15h8"/>',
    "scroll": '<path d="M8 4 5 7l3 3M5 7h8m3 13 3-3-3-3m3 3h-8"/>',
    "width_min": '<path d="M3 7v10M21 7v10M7 12h10M10 9l-3 3 3 3m4-6 3 3-3 3"/>',
    "width_max": '<path d="M3 7v10M21 7v10M8 12h8M8 9l-3 3 3 3m8-6 3 3-3 3"/>',
    "shelf_width": '<rect x="3" y="4" width="18" height="14" rx="2"/><path d="M8 21h8m-4-3v3m-6-9h12m-3-3 3 3-3 3m-6-6-3 3 3 3"/>',
    "margin": '<rect x="3" y="3" width="18" height="18" rx="2"/><rect x="7" y="7" width="10" height="10" rx="1"/><path d="M12 3v4m0 10v4M3 12h4m10 0h4"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M7 3v4m10-4v4M3 10h18m-12 5h.01M12 15h.01M15 15h.01M9 18h.01"/>',
    "history": '<path d="M3 12a9 9 0 1 0 2.6-6.4L3 8"/><path d="M3 3v5h5m4-1v5l3 2"/>',
    "trash": '<path d="M3 6h18m-2 0-.9 14H5.9L5 6m4 0V4h6v2m-5 4v6m4-6v6"/>',
    "coffee": '<path d="M4 8h13v8a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4z"/><path d="M17 10h2a2 2 0 0 1 0 4h-2M8 3v2m5-2v2"/>',
    "network": '<circle cx="6" cy="12" r="3"/><circle cx="18" cy="6" r="3"/><circle cx="18" cy="18" r="3"/><path d="m9 11 6-4m-6 6 6 4"/>',
    "branch": '<circle cx="6" cy="5" r="2"/><circle cx="6" cy="19" r="2"/><circle cx="18" cy="17" r="2"/><path d="M6 7v10m12-2v-3a4 4 0 0 0-4-4H6"/>',
    "monitor": '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8m-4-4v4"/>',
    "database": '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
    "code": '<path d="m8 8-4 4 4 4m8-8 4 4-4 4m-3-10-2 12"/>',
    "theme": '<path d="M12 3a9 9 0 1 0 0 18h1.4a2 2 0 0 0 1.4-3.4 1.7 1.7 0 0 1 1.2-2.9H18a3 3 0 0 0 3-3c0-4.8-4-8.7-9-8.7z"/><circle cx="7.5" cy="11" r="1"/><circle cx="10" cy="7.5" r="1"/><circle cx="15" cy="8" r="1"/>',
    "accent": '<path d="M12 3c-3 4-6 7.1-6 11a6 6 0 0 0 12 0c0-3.9-3-7-6-11z"/><path d="M9 15a3 3 0 0 0 3 3"/>',
    "shelf_position": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M5 7h14M5 17h14"/><path d="m8 10 2 2-2 2m8-4-2 2 2 2"/>',
    "search": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5"/>',
    "settings": '<path d="M4 6h16M4 12h16M4 18h16"/><circle cx="9" cy="6" r="2"/><circle cx="15" cy="12" r="2"/><circle cx="8" cy="18" r="2"/>',
}

SETTING_FEATURE_ICON_NAMES = {
    "Show Shelf on Hover": "hover",
    "Show Shelf on Click": "click",
    "Hide Shelf After Pasting": "hide",
    "Highlight Shelf While Dragging": "drag",
    "Show Clip Type Filter": "filter",
    "Keep Running When Closed": "tray",
    "Start With Windows": "startup",
    "Preview Text on Double-Click": "text",
    "Open Images on Double-Click": "image",
    "Skip Image Over 5 MB": "image_skip",
    "Warn When an Image Is Skipped": "warning",
    "Show Clip Indexes": "index",
    "Show Color Previews": "palette",
    "Pin/Unpin Shelf Shortcut": "keyboard",
    "Clip Scroll Speed": "scroll",
    "Minimum Clip Width": "width_min",
    "Maximum Clip Width": "width_max",
    "Shelf Width": "shelf_width",
    "Shelf Edge Margin": "margin",
    "Themes": "theme",
    "Accent Color": "accent",
    "Shelf Position": "shelf_position",
    "Search installed apps": "search",
    "Browse Copy Date": "calendar",
    "Keep History For": "history",
    "Clear All History": "trash",
    "Buy Me a Coffee": "coffee",
    "LinkedIn": "network",
    "GitHub": "branch",
    "Platform": "monitor",
    "Your Data": "database",
    "Open Source": "code",
}

THEME_PICKER = {
    "card_margins": (22, 20, 22, 22),
    "option_size": (166, 126),
    "preview_inset": 7,
    "preview_height": 78,
    "preview_radius": 9,
    "preview_panel_inset": 10,
    "preview_panel_radius": 8,
    "preview_accent_size": 20,
    "preview_accent_radius": 5,
    "option_radius": 11,
    "option_label_size": 13,
    "row_spacing": 14,
    "selected_badge_size": 14,
    "section_title_size": 23,
    "section_title_weight": 500,
    "section_gap": 12,
    "accent_section_gap": 18,
}
SHELF_POSITION_PICKER = {
    "card_margins": (22, 20, 22, 22),
    "option_size": THEME_PICKER["option_size"],
    "preview_inset": THEME_PICKER["preview_inset"],
    "preview_height": THEME_PICKER["preview_height"],
    "preview_radius": THEME_PICKER["preview_radius"],
    "option_radius": THEME_PICKER["option_radius"],
    "label_size": THEME_PICKER["option_label_size"],
    "selected_badge_size": THEME_PICKER["selected_badge_size"],
    "row_spacing": THEME_PICKER["row_spacing"],
    "screen_inset": 12,
    "screen_radius": 7,
    "shelf_width": 50,
    "shelf_height": 6,
    "shelf_radius": 3,
    "section_gap": 12,
}
ACCENT_PICKER = {
    "option_size": (66, 68),
    "swatch_size": 40,
    "swatch_top": 5,
    "ring_inset": 4,
    "border_width": 2,
    "row_spacing": 12,
    "label_size": 10,
    "label_gap": 5,
}
ACCENT_LABELS = (
    "Blue",
    "Purple",
    "Indigo",
    "Amber",
    "Jade",
    "Green",
    "Teal",
)


# Shared non-color appearance settings for the shelf and its contents.
# Theme JSON files supply all color values.
SHELF = {
    "height": 52,
    "top_margin": 6,
    "padding": (9, 0, 9, 0),
    "margin": (0, 0, 0, 0),
    "spacing": 5,
    "chip_spacing": 10,
    "filter_spacing": 10,
    "filter_icon_size": 22,
    "border_width": 2,
    "border_radius": 27,
    "shadow_blur_radius": 10,
    "shadow_offset": (0, 1),
    "width_ratio": 0.7,
    "width_ratio_min": 0.30,
    "width_ratio_max": 0.98,
}

CHIP = {
    "height": 32,
    "minimum_width": 70,
    "maximum_width": 350,
    "minimum_width_limit": 70,
    "maximum_width_limit": 550,
    "padding": (10, 0, 10, 0),
    "spacing": 8,
    "border_radius": 15,
    "border_width": 1,
    "shadow_blur_radius": 8,
    "shadow_offset": (0, 1),
    "shadow_margin": 1,
    "font_size": 15,
    "font_weight": 600,
    "icon_font_weight": 800,
    "index_font_size": 11,
    "index_font_weight": 700,
    "icon_size": 18,
    "pinned_indicator_size": 8,
    "icon_font_size": 11,
    "open_icon_path": "assets/icons/open_link.svg",
    "open_icon_size": 18,
    "folder_icon_path": "assets/icons/folder.svg",
    "file_icon_path": "assets/icons/file.svg",
    "favicon_size": 22,
    "folder_icon_size": 22,
    "color_preview_size": 22,
    "color_preview_border_width": 0,
    "thumbnail": {
        "width": 48,
        "height": 26,
        "border_radius": 6,
        "shadow_blur_radius": 6,
        "shadow_offset": (0, 1),
    },
}

CONTEXT_MENU = {
    "border_width": 2,
    "border_radius": 50,
    "padding": 6,
    "item_size": 16,
    "item_padding": 5,
    "item_margin": 2,
    "item_border_radius": 7,
    "icon_size": 18,
    "icon_stroke_width": 2,
    "pin_icon": '<path d=\"M12 17v5\"/><path d=\"M9 10.76a2 2 0 0 1-1.11 1.79l-1.78.9A2 2 0 0 0 5 15.24V16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-.76a2 2 0 0 0-1.11-1.79l-1.78-.9A2 2 0 0 1 15 10.76V7a1 1 0 0 1 1-1 2 2 0 0 0 0-4H8a2 2 0 0 0 0 4 1 1 0 0 1 1 1z\"/>',
    "unpin_icon": '<path d="M12 17v5"/><path d="M15 9.34V7a1 1 0 0 1 1-1 2 2 0 0 0 0-4H7.89"/><path d="m2 2 20 20"/><path d="M9 9v1.76a2 2 0 0 1-1.11 1.79l-1.78.9A2 2 0 0 0 5 15.24V16a1 1 0 0 0 1 1h11"/>',
    "copy_icon": '<rect x="8" y="7" width="11" height="13" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2h2"/>',
    "delete_icon": '<path d="M10 11v6"/><path d="M14 11v6"/><path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6"/><path d="M3 6h18"/><path d="M8 6V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/>',
    "clear_icon": '<path d="m16 22-1-4"/><path d="M19 14a1 1 0 0 0 1-1v-1a2 2 0 0 0-2-2h-3a1 1 0 0 1-1-1V4a2 2 0 0 0-4 0v5a1 1 0 0 1-1 1H6a2 2 0 0 0-2 2v1a1 1 0 0 0 1 1"/><path d="M19 14H5l-1.973 6.767A1 1 0 0 0 4 22h16a1 1 0 0 0 .973-1.233z"/><path d="m8 22 1-4"/>',
}

EMPTY_STATE = {
    "text": "Nothing Here",
    "font_size": 17,
    "font_weight": 600,
    "padding": (5, 12),
    "left_padding": 15,
    "icon_enabled": True,
    "icon_path": "assets/icons/clear.svg",
    "icon_size": 22,
    "icon_spacing": 5,
}

PREVIEW = {
    "minimum_height": 66,
    "border_width": 1,
    "border_radius": 12,
    "padding": (10, 12),
    "font_size": 13,
}

TEXT_PREVIEW = {
    "font_family": "Inter",
    "font_size": 13,
    "padding": (12, 12, 12, 12),
    "text_padding": 8,
    "max_width_ratio": 0.85,
    "max_height_ratio": 0.85,
    "min_width": 420,
    "min_height": 190,
    "max_min_width": 360,
    "max_min_height": 240,
    "measurement_sample_length": 20000,
    "measurement_max_columns": 100,
    "measurement_min_columns": 40,
    "measurement_max_lines": 100,
    "horizontal_padding_allowance": 72,
    "vertical_padding_allowance": 100,
}
SCROLL_VIEWPORT = {
    "border_radius": 40,
    "edge_fade": {
        "enabled": True,
        "width": 40,
        "alpha_stops": ((0.0, 0.0), (0.35, 0.2), (0.7, 0.7), (1.0, 1.0)),
    },
}
NOTIFICATION = {
    "title_font_size": 14,
    "title_font_weight": 600,
    "message_font_size": 12,
    "message_font_weight": 400,
    "border_radius": 12,
    "padding": (12, 16),
    "width": 360,
    "duration_ms": 4500,
    "border_width": 1,
    "card_spacing": 12,
    "accent_bar_width": 4,
    "text_spacing": 3,
    "accent_radius": 2,
    "screen_edge_margin": 20,
}
THEME_LAYOUT = {
    "shelf": SHELF,
    "chip": CHIP,
    "context_menu": CONTEXT_MENU,
    "empty": EMPTY_STATE,
    "preview": PREVIEW,
    "text_preview": TEXT_PREVIEW,
    "scroll_viewport": SCROLL_VIEWPORT,
    "notification": NOTIFICATION,
}
TRAY_MENU = {
    "width": 120,
    "icon_size": 22,
    "icon_stroke_width": 2.2,
    "radius": 10,
    "border_width": 1,
    "font_family": "Inter, 'Segoe UI', sans-serif",
    "font_size": 15,
    "font_weight": 600,
    "padding": (2, 2),
    "item_padding": (4, 4),
    "item_content_left_padding": 6,
    "item_margin": (3, 3),
    "item_radius": 7,
    "item_min_width": 64,
    "separator_height": 1,
    "separator_margins": (4, 8),
}


def component(section, key, default=None):
    """Read a shared non-color UI value."""
    return globals().get(section, {}).get(key, default)

# Settings stylesheet builders. Colors are supplied by the active theme.
def settings_stylesheet(palette):
    p = palette
    f = FONT
    scrollbar_track = p.get("scrollbar_track", p["control_background"])
    scrollbar_thumb = p.get("scrollbar_thumb", p["secondary_text"])
    scrollbar_thumb_hover = p.get("scrollbar_thumb_hover", p["accent"])
    return f"""
        QDialog {{ background: {p['background']}; color: {p['text']}; font-family: {FONT_FAMILY}; font-size: {f['dialog_size']}px; }}
        QDialog QWidget {{ font-family: {FONT_FAMILY}; }}
        QStackedWidget#settingsPages {{ background: {p['background']}; }}
        QScrollArea#settingsPageScroll {{ background: {p['background']}; border: none; }}
        QWidget#settingsPageContent {{ background: {p['background']}; }}
        QWidget#settingsPage {{ background: {p['background']}; }}
        QFrame#settingsControlPanel {{ background: {p['surface']}; border: {SETTINGS_PANEL_BORDER_WIDTH}px solid {p['border']}; border-radius: {SIDEBAR_PANEL_RADIUS}px; }}
        QListWidget#settingsSidebar, QListWidget#settingsSidebar::viewport {{ background: transparent; border: none; }}
        QListWidget#settingsSidebar {{ padding: {SIDEBAR_PADDING[0]}px {SIDEBAR_PADDING[1]}px; outline: none; }}
        QListWidget#settingsSidebar::item {{ background: transparent; border: none; padding: 0; margin: {NAV_ITEM_MARGINS[0]}px {NAV_ITEM_MARGINS[1]}px; }}
        QWidget#settingsNavRow {{ background: transparent; border-radius: {NAV_ROW_RADIUS}px; }}
        QLabel#settingsNavLabel {{ color: {p['text']}; font-weight: {f['sidebar_weight']}; }}
        QLabel#pageHeading {{ color: {p['text']}; font-size: {f['page_title_size']}px; font-weight: {f['page_title_weight']}; }}
        QLabel#pageSubtitle {{ color: {p['secondary_text']}; font-size: {f['page_subtitle_size']}px; font-weight: {f['page_subtitle_weight']}; padding-bottom: {SUBTITLE_BOTTOM_PADDING}px; }}
        QLabel#appearanceSectionTitle {{ color: {p['text']}; font-size: {THEME_PICKER['section_title_size']}px; font-weight: {THEME_PICKER['section_title_weight']}; }}
        QLabel#aboutAppName {{ color: {p['text']}; font-size: 28px; font-weight: 700; }}
        QLabel#aboutAppIcon {{ background: {p['control_background']}; border: {SETTINGS_CARD_BORDER_WIDTH}px solid {p['border']}; border-radius: 16px; }}
        QLabel#aboutVersionBadge {{ color: {p['accent']}; background: {p['control_background']}; border: {BUTTON_BORDER_WIDTH}px solid {p['control_border']}; border-radius: 10px; padding: 5px 10px; font-size: {f['dialog_size']}px; font-weight: 600; }}
        QLabel#aboutFactValue {{ color: {p['text']}; font-size: {f['control_size']}px; font-weight: {f['control_weight']}; }}
        QFrame#settingsCard {{ background: {p['surface']}; border: {SETTINGS_CARD_BORDER_WIDTH}px solid {p['border']}; border-radius: {CARD_RADIUS}px; }}
        QLabel#browseDateTitle {{ color: {p['text']}; font-size: {f['setting_title_size']}px; font-weight: {f['setting_title_weight']}; }}
        QLabel#browseDateDescription {{ color: {p['secondary_text']}; font-size: {f['setting_description_size']}px; font-weight: {f['setting_description_weight']}; }}
        QLabel#browseDateValue {{ color: {p['text']}; font-size: {f['history_date_size']}px; font-weight: 500; padding-right: {HISTORY_DATE_VALUE_RIGHT_PADDING}px; }}
        QFrame#rowSeparator {{ background: {p['border']}; border: none; }}
        QPushButton#clearHistoryButton {{ color: {p['danger']}; background: {p['control_background']}; border: {BUTTON_BORDER_WIDTH}px solid {p['border']}; border-radius: {CLEAR_BUTTON_RADIUS}px; padding: {CLEAR_BUTTON_PADDING[0]}px {CLEAR_BUTTON_PADDING[1]}px; font-size: {f['control_size']}px; font-weight: {f['control_weight']}; }}
        QPushButton#clearHistoryButton:hover {{ background: {p['control_hover_background']}; border-color: {p['danger']}; }}
        QPushButton#clearHistoryButton:pressed {{ background: {p['surface_hover']}; }}
        QPushButton#supportLinkButton {{ color: {p['text']}; background: {p['control_background']}; border: {BUTTON_BORDER_WIDTH}px solid {p['control_border']}; border-radius: {CONTROL_RADIUS}px; padding: {CLEAR_BUTTON_PADDING[0]}px {CLEAR_BUTTON_PADDING[1]}px; font-size: {f['control_size']}px; font-weight: {f['control_weight']}; }}
        QPushButton#supportLinkButton:hover {{ background: {p['control_hover_background']}; border-color: {p['control_hover_border']}; }}
        QPushButton#supportLinkButton:pressed {{ background: {p['surface_hover']}; }}
        QLabel#settingTitle {{ color: {p['text']}; font-size: {f['setting_title_size']}px; font-weight: {f['setting_title_weight']}; }}
        QLabel#settingDescription {{ color: {p['secondary_text']}; font-size: {f['setting_description_size']}px; font-weight: {f['setting_description_weight']}; }}
        QCheckBox#settingsSwitch {{ background: transparent; border: none; }}
        QComboBox, QSpinBox, QDoubleSpinBox {{ color: {p['text']}; background: {p['control_background']}; border: {CONTROL_BORDER_WIDTH}px solid {p['control_border']}; border-radius: {CONTROL_RADIUS}px; padding: {CONTROL_PADDING[0]}px {CONTROL_PADDING[1]}px; min-height: {CONTROL_MIN_HEIGHT}px; font-size: {f['control_size']}px; font-weight: {f['control_weight']}; selection-background-color: {p['accent']}; selection-color: {p['white']}; }}
        QSlider#historyDateSlider {{ min-width: 180px; min-height: 64px; }}
        QSlider#historyDateSlider::groove:horizontal {{ height: 12px; background: transparent; }}
        QSlider#historyDateSlider::sub-page:horizontal, QSlider#historyDateSlider::add-page:horizontal {{ background: transparent; }}
        QSlider#historyDateSlider::handle:horizontal {{ width: 44px; margin: -16px 0; background: transparent; border: none; }}
        QComboBox:hover, QSpinBox:hover, QDoubleSpinBox:hover {{ color: {p['text']}; background: {p['control_hover_background']}; border-color: {p['control_hover_border']}; }}
        QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus {{ border: {CONTROL_FOCUS_BORDER_WIDTH}px solid {p['control_focus_border']}; }}
        QLineEdit, QSpinBox QLineEdit, QDoubleSpinBox QLineEdit {{ color: {p['text']}; selection-background-color: {p['accent']}; selection-color: {p['white']}; font-weight: {f['control_weight']}; }}
        QFrame#excludedAppsSearchField {{ background: {p['excluded_apps_search_background']}; border: 1px solid {p['control_border']}; border-radius: 20px; min-height: 64px; }}
        QLineEdit#excludedAppsSearch {{ color: {p['text']}; background: transparent; border: none; padding: 0; min-height: 40px; font-size: 20px; font-weight: 500; }}
        QToolButton#excludedAppsClearButton {{ color: {p['secondary_text']}; background: transparent; border: none; border-radius: 15px; font-size: 26px; font-weight: 300; padding: 0; }}
        QToolButton#excludedAppsClearButton:hover {{ color: {p['text']}; background: {p['surface_hover']}; }}
        QListWidget#excludedAppsResults {{ color: {p['text']}; background: {p['surface']}; border: 1px solid {p['border']}; border-radius: 12px; outline: none; padding: 4px; }}
        QListWidget#excludedAppsResults::item {{ color: {p['text']}; font-size: 18px; min-height: 50px; padding: 8px 12px; border-radius: 8px; }}
        QListWidget#excludedAppsResults::item:hover, QListWidget#excludedAppsResults::item:selected {{ background: {p['surface_hover']}; }}
        QFrame#excludedAppsDivider {{ background: {p['border']}; border: none; }}
        QFrame#excludedAppRow {{ background: {p['surface']}; border: 1px solid {p['border']}; border-radius: 18px; }}
        QLabel#excludedAppName {{ color: {p['secondary_text']}; font-size: 18px; font-weight: 500; }}
        QLabel#excludedAppFallbackIcon {{ color: {p['white']}; background: {p['accent']}; border: none; border-radius: 9px; font-size: 18px; font-weight: 700; }}
        QPushButton#removeExcludedAppButton {{ color: {p['secondary_text']}; background: {p['surface_hover']}; border: none; border-radius: 9px; font-size: 24px; padding: 0; padding-bottom: 3px; }}
        QPushButton#removeExcludedAppButton:hover {{ color: {p['text']}; background: {p['control_hover_background']}; }}
        QScrollBar:vertical {{ background: {scrollbar_track}; width: {SCROLLBAR_WIDTH}px; margin: {SCROLLBAR_MARGIN[0]}px {SCROLLBAR_MARGIN[1]}px; border-radius: {SCROLLBAR_RADIUS}px; }}
        QScrollBar::handle:vertical {{ background: {scrollbar_thumb}; min-height: {SCROLLBAR_HANDLE_MIN_HEIGHT}px; border-radius: {SCROLLBAR_RADIUS}px; margin: 1px; }}
        QScrollBar::handle:vertical:hover, QScrollBar::handle:vertical:pressed {{ background: {scrollbar_thumb_hover}; }}
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0; }}
        QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{ background: transparent; }}
        QScrollBar:horizontal {{ height: 0; margin: 0; }}
    """


def confirmation_stylesheet(palette):
    p = palette
    return f"""
        QDialog#clearHistoryDialog {{ background: {p['background']}; color: {p['text']}; font-family: {FONT_FAMILY}; }}
        QLabel#clearHistoryWarningIcon {{ color: {p['danger']}; background: {p['surface']}; border: {BUTTON_BORDER_WIDTH}px solid {p['danger']}; border-radius: 21px; font-size: 23px; font-weight: 700; }}
        QLabel#clearHistoryTitle {{ color: {p['text']}; font-family: {FONT_FAMILY}; font-size: 17px; font-weight: 600; }}
        QLabel#clearHistoryDescription {{ color: {p['secondary_text']}; font-family: {FONT_FAMILY}; font-size: {FONT['dialog_size']}px; }}
        QFrame#clearHistoryDivider {{ background: {p['border']}; border: none; }}
        QPushButton#cancelClearButton, QPushButton#confirmClearButton {{ background: {p['surface']}; border: {BUTTON_BORDER_WIDTH}px solid {p['control_border']}; border-radius: {CONFIRMATION_BUTTON_RADIUS}px; padding: {CONFIRMATION_BUTTON_PADDING[0]}px {CONFIRMATION_BUTTON_PADDING[1]}px; min-width: 88px; min-height: 22px; font-family: {FONT_FAMILY}; font-size: {FONT['dialog_size']}px; font-weight: {CONFIRMATION_BUTTON_WEIGHT}; }}
        QPushButton#cancelClearButton {{ color: {p['text']}; }}
        QPushButton#confirmClearButton {{ color: {p['danger']}; border-color: {p['danger']}; font-weight: 600; }}
        QPushButton#cancelClearButton:hover, QPushButton#confirmClearButton:hover {{ background: {p['surface_hover']}; }}
        QPushButton:focus {{ outline: none; }}
    """
