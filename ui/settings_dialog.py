from datetime import date

from PySide6.QtCore import QEasingCurve, QPoint, QRect, Property, QPropertyAnimation, QSize, Qt, Signal, QByteArray, QUrl, QFileInfo
from PySide6.QtGui import QDesktopServices, QColor, QFont, QFontDatabase, QIcon, QLinearGradient, QPainter, QPen
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QAbstractItemView,
    QButtonGroup,
    QDialog,
    QDoubleSpinBox,
    QFileIconProvider,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QPushButton,
    QScrollArea,
    QSpinBox,
    QSlider,
    QStackedWidget,
    QStyle,
    QStyleOptionSlider,
    QToolButton,
    QVBoxLayout,
    QWidget,
)

from config import (
    APP_NAME,
    APP_VERSION,
    CHIP_WIDTH_MAX_LIMIT,
    CHIP_WIDTH_MIN_LIMIT,
    CLIPBOARD_HISTORY_RETENTION_MAX_DAYS,
    CLIPBOARD_HISTORY_RETENTION_MIN_DAYS,
    SHELF_WIDTH_RATIO_MAX,
    SHELF_WIDTH_RATIO_MIN,
)
from animation_config import CHIP_SCROLL_SPEED_MIN, CHIP_SCROLL_SPEED_MAX
from core.shelf_hotkey import (
    format_shelf_toggle_shortcut,
    normalize_shelf_toggle_shortcut,
)
import ui_config as appearance
from ui.loading_ripple import LoadingRipple


class SettingsNavRow(QWidget):
    clicked = Signal()

    def __init__(self, palette, parent=None):
        super().__init__(parent)
        self._active = False
        self._hovered = False
        self._accent = QColor(palette["accent"])
        self._hover_color = QColor(palette["surface_hover"])
        self._text_color = QColor(palette["text"])

    def set_active(self, active):
        self._active = bool(active)
        self.update()

    def set_colors(self, accent, hover_color, text_color=None):
        self._accent = accent
        self._hover_color = hover_color
        if text_color is not None:
            self._text_color = text_color
        self.setStyleSheet(f"QLabel#settingsNavLabel {{ color: {self._text_color.name()}; }}")
        self.update()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.clicked.emit()
        super().mousePressEvent(event)

    def enterEvent(self, event):
        self._hovered = True
        self.update()
        super().enterEvent(event)

    def leaveEvent(self, event):
        self._hovered = False
        self.update()
        super().leaveEvent(event)

    def paintEvent(self, event):
        if not self._active and not self._hovered:
            return
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(self._accent if self._active else self._hover_color)
        painter.drawRoundedRect(
            self.rect().adjusted(*appearance.NAV_ROW_INSET),
            appearance.NAV_ROW_RADIUS,
            appearance.NAV_ROW_RADIUS,
        )


class SettingsNavIcon(QWidget):
    """Consistent-size semantic line icon for a Settings section."""

    def __init__(self, icon_name, palette, parent=None):
        super().__init__(parent)
        self.icon_name = icon_name
        self._active = False
        self._accent = QColor(palette["accent"])
        self._selected_color = QColor(palette["white"])
        self.setFixedSize(appearance.NAV_ICON_SIZE, appearance.NAV_ICON_SIZE)

    def set_colors(self, accent, selected_color):
        self._accent = accent
        self._selected_color = selected_color
        self.update()

    def set_active(self, active):
        if self._active != bool(active):
            self._active = bool(active)
            self.update()

    def paintEvent(self, event):
        color = self._selected_color.name() if self._active else self._accent.name()
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{appearance.NAV_ICON_VIEWBOX_SIZE}" height="{appearance.NAV_ICON_VIEWBOX_SIZE}" '
            f'viewBox="0 0 {appearance.NAV_ICON_VIEWBOX_SIZE} {appearance.NAV_ICON_VIEWBOX_SIZE}" fill="none" stroke="{color}" '
            f'stroke-width="{appearance.NAV_ICON_STROKE_WIDTH}" stroke-linecap="round" stroke-linejoin="round">'
            + appearance.NAV_ICON_PATHS[self.icon_name] + '</svg>'
        )
        renderer = QSvgRenderer(QByteArray(svg.encode("utf-8")))
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        renderer.render(painter, self.rect())


class SettingFeatureIcon(QWidget):
    """Small theme-aware line icon for an individual settings feature."""

    def __init__(self, icon_name, palette, parent=None):
        super().__init__(parent)
        self.icon_name = icon_name
        self._color = QColor(palette["text"])
        self.setFixedSize(
            appearance.SETTING_FEATURE_ICON_SIZE,
            appearance.SETTING_FEATURE_ICON_SIZE,
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)

    def set_color(self, color):
        self._color = QColor(color)
        self.update()

    def paintEvent(self, event):
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" '
            f'viewBox="0 0 24 24" fill="none" stroke="{self._color.name()}" '
            f'stroke-width="{appearance.SETTING_FEATURE_ICON_STROKE_WIDTH}" '
            'stroke-linecap="round" stroke-linejoin="round">'
            + appearance.SETTING_FEATURE_ICON_PATHS.get(
                self.icon_name,
                appearance.SETTING_FEATURE_ICON_PATHS["settings"],
            )
            + '</svg>'
        )
        renderer = QSvgRenderer(QByteArray(svg.encode("utf-8")))
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        renderer.render(painter, self.rect())


class ThemeOptionButton(QPushButton):
    """Theme preview swatch with a clear selected outline and label."""

    def __init__(self, theme_id, title, preview_colors, palette, parent=None):
        super().__init__(parent)
        self.theme_id = theme_id
        self._preview_colors = dict(preview_colors)
        self._text_color = QColor(palette["text"])
        self._border_color = QColor(palette.get("control_focus_border", palette["border"]))
        self._accent_color = QColor(palette["accent"])
        self._surface_color = QColor(palette["surface"])
        self._hovered = False
        self._title = title
        self.setCheckable(True)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setAccessibleName(f"{title} theme")
        self.setFixedSize(*appearance.THEME_PICKER["option_size"])
        self.setStyleSheet("QPushButton { background: transparent; border: none; }")

    def set_palette(self, palette, preview_colors=None):
        self._text_color = QColor(palette["text"])
        self._border_color = QColor(palette.get("control_focus_border", palette["border"]))
        self._accent_color = QColor(palette["accent"])
        self._surface_color = QColor(palette["surface"])
        if preview_colors is not None:
            self._preview_colors = dict(preview_colors)
        self.update()

    def enterEvent(self, event):
        self._hovered = True
        self.update()
        super().enterEvent(event)

    def leaveEvent(self, event):
        self._hovered = False
        self.update()
        super().leaveEvent(event)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        cfg = appearance.THEME_PICKER
        option_rect = self.rect().adjusted(1, 1, -1, -1)
        outline = QColor(self._accent_color if self.isChecked() else self._border_color)
        if self._hovered and not self.isChecked():
            outline = QColor(self._accent_color)
            outline.setAlpha(150)
        painter.setPen(QPen(outline, 2 if self.isChecked() else 1.25))
        painter.setBrush(self._surface_color)
        painter.drawRoundedRect(option_rect, cfg["option_radius"], cfg["option_radius"])

        preview = option_rect.adjusted(
            cfg["preview_inset"],
            cfg["preview_inset"],
            -cfg["preview_inset"],
            -(option_rect.height() - cfg["preview_height"] - cfg["preview_inset"]),
        )
        preview_background = QColor(self._preview_colors.get("background", self._surface_color.name()))
        preview_surface = QColor(self._preview_colors.get("surface", self._surface_color.name()))
        preview_accent = self._accent_color
        gradient = QLinearGradient(preview.topLeft(), preview.bottomRight())
        gradient.setColorAt(0.0, preview_background)
        gradient.setColorAt(1.0, preview_surface)
        # Keep the thumbnail quiet: the theme card itself carries the outline,
        # while the preview reads as a small color sample rather than a mock UI.
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(gradient)
        painter.drawRoundedRect(preview, cfg["preview_radius"], cfg["preview_radius"])

        inset = cfg["preview_panel_inset"]
        panel = preview.adjusted(inset, inset, -inset, -inset)
        panel.setRight(panel.right() - cfg["preview_accent_size"] // 2)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(preview_surface)
        painter.drawRoundedRect(panel, cfg["preview_panel_radius"], cfg["preview_panel_radius"])

        accent_size = cfg["preview_accent_size"]
        accent_tile = QRect(
            preview.right() - accent_size - 8,
            preview.bottom() - accent_size - 8,
            accent_size,
            accent_size,
        )
        painter.setPen(QPen(preview_background, 1))
        painter.setBrush(preview_accent)
        painter.drawRoundedRect(accent_tile, cfg["preview_accent_radius"], cfg["preview_accent_radius"])

        painter.setPen(self._text_color)
        font = painter.font()
        font.setFamily(appearance.FONT_FAMILY)
        font.setPointSize(cfg["option_label_size"])
        font.setWeight(QFont.Weight.DemiBold if self.isChecked() else QFont.Weight.Medium)
        painter.setFont(font)
        label_rect = option_rect.adjusted(10, cfg["preview_height"] + 10, -24, 0)
        painter.drawText(label_rect, Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft, self._title)
        if self.isChecked():
            badge_size = cfg["selected_badge_size"]
            badge = option_rect.adjusted(
                option_rect.width() - badge_size - 9,
                option_rect.height() - badge_size - 7,
                -9,
                -7,
            )
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(self._accent_color)
            painter.drawEllipse(badge)
            painter.setPen(QPen(QColor("#FFFFFF"), 1.5, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
            painter.drawLine(badge.left() + 3, badge.center().y(), badge.left() + 6, badge.center().y() + 3)
            painter.drawLine(badge.left() + 6, badge.center().y() + 3, badge.left() + 11, badge.center().y() - 3)


class AccentColorButton(QPushButton):
    """Circular accessible accent-color choice."""

    def __init__(self, color, palette, label, parent=None):
        super().__init__(parent)
        self.accent_color = color
        self._selection_color = QColor(palette["text"])
        self.setCheckable(True)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self._label = label
        self.setAccessibleName(f"{label} accent color")
        self.setFixedSize(*appearance.ACCENT_PICKER["option_size"])
        self.setStyleSheet("QPushButton { background: transparent; border: none; }")

    def set_palette(self, palette):
        self._selection_color = QColor(palette["text"])
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        cfg = appearance.ACCENT_PICKER
        diameter = cfg["swatch_size"]
        circle = QRect(
            (self.width() - diameter) // 2,
            cfg["swatch_top"],
            diameter,
            diameter,
        )
        if self.isChecked():
            painter.setPen(QPen(self._selection_color, cfg["border_width"]))
            painter.setBrush(Qt.BrushStyle.NoBrush)
            ring = circle.adjusted(-2, -2, 2, 2)
            painter.drawEllipse(ring)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(self.accent_color))
        painter.drawEllipse(circle)
        label_font = painter.font()
        label_font.setFamily(appearance.FONT_FAMILY)
        label_font.setPointSize(cfg["label_size"])
        label_font.setWeight(QFont.Weight.DemiBold if self.isChecked() else QFont.Weight.Medium)
        painter.setFont(label_font)
        painter.setPen(self._selection_color if self.isChecked() else QColor(self._selection_color.red(), self._selection_color.green(), self._selection_color.blue(), 175))
        label_rect = self.rect().adjusted(
            0,
            cfg["swatch_top"] + diameter + cfg["label_gap"],
            0,
            0,
        )
        painter.drawText(label_rect, Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop, self._label)


class ShelfPositionButton(QPushButton):
    """Small screen preview showing where the shelf will appear."""

    def __init__(self, position, palette, parent=None):
        super().__init__(parent)
        self.position = position
        self._palette = dict(palette)
        self._hovered = False
        self.setCheckable(True)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setAccessibleName(f"Shelf position: {position}")
        self.setFixedSize(*appearance.SHELF_POSITION_PICKER["option_size"])
        self.setStyleSheet("QPushButton { background: transparent; border: none; }")

    def set_palette(self, palette):
        self._palette = dict(palette)
        self.update()

    def enterEvent(self, event):
        self._hovered = True
        self.update()
        super().enterEvent(event)

    def leaveEvent(self, event):
        self._hovered = False
        self.update()
        super().leaveEvent(event)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        cfg = appearance.SHELF_POSITION_PICKER
        p = self._palette
        card = self.rect().adjusted(1, 1, -1, -1)
        outline = QColor(
            p["accent"] if self.isChecked()
            else p.get("control_focus_border", p["border"])
        )
        if self._hovered and not self.isChecked():
            outline = QColor(p["accent"])
            outline.setAlpha(150)
        painter.setPen(QPen(outline, 2 if self.isChecked() else 1.25))
        painter.setBrush(QColor(p["surface"]))
        painter.drawRoundedRect(card, cfg["option_radius"], cfg["option_radius"])

        preview = card.adjusted(
            cfg["preview_inset"], cfg["preview_inset"],
            -cfg["preview_inset"],
            -(card.height() - cfg["preview_height"] - cfg["preview_inset"]),
        )
        gradient = QLinearGradient(preview.topLeft(), preview.bottomRight())
        gradient.setColorAt(0.0, QColor(p["background"]))
        gradient.setColorAt(1.0, QColor(p["surface_hover"]))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(gradient)
        painter.drawRoundedRect(preview, cfg["preview_radius"], cfg["preview_radius"])

        screen = preview.adjusted(cfg["screen_inset"], 8, -cfg["screen_inset"], -8)
        painter.setBrush(QColor(p["surface"]))
        painter.drawRoundedRect(screen, cfg["screen_radius"], cfg["screen_radius"])

        # A single accent shelf marker keeps the preview legible and consistent
        # with the compact color samples used by the theme picker.
        shelf_width = min(cfg["shelf_width"], screen.width() - 16)
        shelf_height = cfg["shelf_height"]
        shelf_y = screen.top() + 5 if self.position == "Top" else screen.bottom() - shelf_height - 5
        shelf = QRect(screen.center().x() - shelf_width // 2, shelf_y, shelf_width, shelf_height)
        painter.setBrush(QColor(p["accent"]))
        painter.drawRoundedRect(shelf, cfg["shelf_radius"], cfg["shelf_radius"])

        label = card.adjusted(10, cfg["preview_height"] + 10, -24, 0)
        painter.setPen(QColor(p["text"]))
        font = painter.font()
        font.setFamily(appearance.FONT_FAMILY)
        font.setPointSize(cfg["label_size"])
        font.setWeight(QFont.Weight.DemiBold if self.isChecked() else QFont.Weight.Medium)
        painter.setFont(font)
        painter.drawText(label, Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft, self.position)

        if self.isChecked():
            badge_size = cfg["selected_badge_size"]
            badge = card.adjusted(card.width() - badge_size - 9, card.height() - badge_size - 7, -9, -7)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(p["accent"]))
            painter.drawEllipse(badge)
            painter.setPen(QPen(QColor(p["white"]), 1.5, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
            painter.drawLine(badge.left() + 3, badge.center().y(), badge.left() + 6, badge.center().y() + 3)
            painter.drawLine(badge.left() + 6, badge.center().y() + 3, badge.left() + 11, badge.center().y() - 3)


class SettingsSpinBox(QSpinBox):
    """Let the settings page scroll on wheel input unless editing this value."""

    def wheelEvent(self, event):
        if not self.hasFocus():
            event.ignore()
            return
        super().wheelEvent(event)


class SettingsDoubleSpinBox(QDoubleSpinBox):
    """Avoid changing numeric settings accidentally while scrolling the page."""

    def wheelEvent(self, event):
        if not self.hasFocus():
            event.ignore()
            return
        super().wheelEvent(event)


class HistoryDateSlider(QSlider):
    """Discrete date slider with a visible marker for every available date."""

    def __init__(self, palette, parent=None):
        super().__init__(Qt.Orientation.Horizontal, parent)
        self._date_palette = palette

    def set_palette(self, palette):
        self._date_palette = palette
        self.update()

    def paintEvent(self, event):
        super().paintEvent(event)
        option = QStyleOptionSlider()
        self.initStyleOption(option)
        groove = self.style().subControlRect(
            QStyle.ComplexControl.CC_Slider, option,
            QStyle.SubControl.SC_SliderGroove, self,
        )
        handle = self.style().subControlRect(
            QStyle.ComplexControl.CC_Slider, option,
            QStyle.SubControl.SC_SliderHandle, self,
        )
        left = groove.left() + handle.width() / 2
        right = groove.right() - handle.width() / 2
        if right <= left:
            return
        center_y = groove.center().y()
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        line_color = self._date_palette.get(
            "history_slider_line",
            self._date_palette["secondary_text"],
        )
        dot_color = self._date_palette.get(
            "history_slider_dots",
            self._date_palette["secondary_text"],
        )
        painter.setPen(QPen(QColor(line_color), 8, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        painter.drawLine(QPoint(round(left), center_y), QPoint(round(right), center_y))
        painter.setPen(Qt.PenStyle.NoPen)
        span = self.maximum() - self.minimum()
        for index in range(self.minimum(), self.maximum() + 1):
            ratio = (index - self.minimum()) / span if span else 0.5
            x = left + ratio * (right - left)
            active = index == self.value()
            radius = 12 if active else 8
            color = self._date_palette["accent"] if active else dot_color
            painter.setBrush(QColor(color))
            painter.drawEllipse(QPoint(round(x), center_y), radius, radius)


class ShortcutCaptureButton(QPushButton):
    shortcutChanged = Signal(str)

    _MODIFIER_KEYS = {
        Qt.Key.Key_Control: "ctrl",
        Qt.Key.Key_Alt: "alt",
        Qt.Key.Key_Shift: "shift",
        Qt.Key.Key_Meta: "win",
    }

    def __init__(self, shortcut, parent=None):
        super().__init__(parent)
        self.setObjectName("supportLinkButton")
        self.setMinimumWidth(max(appearance.CONTROL_MIN_WIDTH, 170))
        self._shortcut = normalize_shelf_toggle_shortcut(shortcut)
        self._capturing = False
        self._pressed_modifiers = set()
        self.setToolTip("Click to record a shortcut. Press Escape to cancel.")
        self._show_shortcut()
        self.clicked.connect(self.begin_capture)

    @property
    def is_capturing(self):
        return self._capturing

    def begin_capture(self):
        self._capturing = True
        self._pressed_modifiers.clear()
        self.setText("Press shortcut…")
        self.setFocus(Qt.FocusReason.MouseFocusReason)
        self.grabKeyboard()

    def keyPressEvent(self, event):
        if not self._capturing:
            super().keyPressEvent(event)
            return

        key = event.key()
        if key == Qt.Key.Key_Escape and not event.modifiers():
            self._finish_capture()
            event.accept()
            return

        self._pressed_modifiers.update(self._modifiers_from_event(event.modifiers()))
        modifier = self._MODIFIER_KEYS.get(key)
        if modifier:
            self._pressed_modifiers.add(modifier)
            event.accept()
            return

        key_name = self._key_name(key)
        modifiers = self._modifiers_from_event(event.modifiers()) | self._pressed_modifiers
        if key_name and modifiers:
            ordered = [name for name in ("ctrl", "alt", "shift", "win") if name in modifiers]
            self._save_shortcut("+".join((*ordered, key_name)))
        elif key_name:
            self.setText("Add a modifier key")
        event.accept()

    def keyReleaseEvent(self, event):
        if self._capturing:
            if (
                event.key() in self._MODIFIER_KEYS
                and self._pressed_modifiers == {"ctrl", "win"}
            ):
                self._save_shortcut("ctrl+win")
            event.accept()
            return
        super().keyReleaseEvent(event)

    def hideEvent(self, event):
        if self._capturing:
            self._finish_capture()
        super().hideEvent(event)

    def _save_shortcut(self, shortcut):
        normalized = normalize_shelf_toggle_shortcut(shortcut)
        self._shortcut = normalized
        self._finish_capture()
        self.shortcutChanged.emit(normalized)

    def _finish_capture(self):
        was_capturing = self._capturing
        self._capturing = False
        self._pressed_modifiers.clear()
        if was_capturing and QWidget.keyboardGrabber() is self:
            self.releaseKeyboard()
        self._show_shortcut()

    def _show_shortcut(self):
        self.setText(format_shelf_toggle_shortcut(self._shortcut))

    @staticmethod
    def _modifiers_from_event(modifiers):
        names = set()
        if modifiers & Qt.KeyboardModifier.ControlModifier:
            names.add("ctrl")
        if modifiers & Qt.KeyboardModifier.AltModifier:
            names.add("alt")
        if modifiers & Qt.KeyboardModifier.ShiftModifier:
            names.add("shift")
        if modifiers & Qt.KeyboardModifier.MetaModifier:
            names.add("win")
        return names

    @staticmethod
    def _key_name(key):
        if Qt.Key.Key_A <= key <= Qt.Key.Key_Z:
            return chr(key).lower()
        if Qt.Key.Key_0 <= key <= Qt.Key.Key_9:
            return chr(key)
        if Qt.Key.Key_F1 <= key <= Qt.Key.Key_F24:
            return f"f{key - Qt.Key.Key_F1 + 1}"
        return {
            Qt.Key.Key_Backspace: "backspace",
            Qt.Key.Key_Delete: "delete",
            Qt.Key.Key_Down: "down",
            Qt.Key.Key_End: "end",
            Qt.Key.Key_Enter: "enter",
            Qt.Key.Key_Return: "enter",
            Qt.Key.Key_Home: "home",
            Qt.Key.Key_Insert: "insert",
            Qt.Key.Key_Left: "left",
            Qt.Key.Key_PageDown: "pagedown",
            Qt.Key.Key_PageUp: "pageup",
            Qt.Key.Key_Right: "right",
            Qt.Key.Key_Space: "space",
            Qt.Key.Key_Tab: "tab",
            Qt.Key.Key_Up: "up",
        }.get(key)


class SettingsDialog(QDialog):
    def __init__(
        self,
        *,
        show_on_hover,
        show_on_click,
        hide_on_paste,
        highlight_shelf_on_drag,
        show_clip_type_filter,
        clip_scroll_speed,
        show_clip_indexes,
        color_preview_enabled,
        text_preview_on_double_click,
        open_images_on_double_click,
        prevent_oversize_items,
        show_oversize_warning,
        close_to_tray,
        start_with_windows,
        chip_min_width,
        chip_max_width,
        shelf_width_ratio,
        shelf_top_margin,
        shelf_position,
        shelf_toggle_shortcut,
        theme_name,
        available_themes,
        theme_previews,
        accent_color,
        accent_options,
        history_dates,
        selected_history_date,
        history_retention_days,
        excluded_apps,
        available_apps,
        history_loading=False,
        theme,
        on_show_on_hover,
        on_show_on_click,
        on_hide_on_paste,
        on_highlight_shelf_on_drag,
        on_show_clip_type_filter,
        on_clip_scroll_speed,
        on_show_clip_indexes,
        on_color_preview,
        on_text_preview_on_double_click,
        on_open_images_on_double_click,
        on_prevent_oversize_items,
        on_oversize_warning,
        on_close_to_tray,
        on_start_with_windows,
        on_chip_min_width,
        on_chip_max_width,
        on_shelf_width_ratio,
        on_shelf_top_margin,
        on_shelf_position,
        on_shelf_toggle_shortcut,
        on_history_date,
        on_history_retention_days,
        on_clear_all_history,
        on_excluded_apps,
        on_theme,
        on_accent_color,
        parent=None,
    ):
        super().__init__(parent)
        self.setWindowFlag(Qt.WindowType.WindowContextHelpButtonHint, False)
        self.setWindowFlag(Qt.WindowType.WindowMinimizeButtonHint, True)
        self.setWindowFlag(Qt.WindowType.WindowMaximizeButtonHint, True)
        self._theme_palette = dict(theme["settings"])
        self._accent_color = accent_color
        self._theme_previews = dict(theme_previews)
        QFontDatabase.addApplicationFont(str(appearance.FONT_FILE))
        self.resize(*appearance.WINDOW_SIZE)

        root = QHBoxLayout(self)
        root.setContentsMargins(*appearance.ROOT_MARGINS)
        root.setSpacing(appearance.ROOT_SPACING)

        self.sidebar_panel = QFrame()
        self.sidebar_panel.setObjectName("settingsControlPanel")
        self.sidebar_panel.setFixedWidth(appearance.SIDEBAR_WIDTH)
        sidebar_panel_layout = QVBoxLayout(self.sidebar_panel)
        sidebar_panel_layout.setContentsMargins(*appearance.SIDEBAR_PANEL_MARGINS)
        sidebar_panel_layout.setSpacing(0)

        self.sidebar = QListWidget()
        self.sidebar.setObjectName("settingsSidebar")
        self.sidebar.setFixedWidth(
            appearance.SIDEBAR_WIDTH - 2 * appearance.SIDEBAR_PANEL_INSET
        )
        self.sidebar.setSpacing(appearance.SIDEBAR_SPACING)
        self.sidebar.setFrameShape(QFrame.NoFrame)
        self.sidebar.setFocusPolicy(Qt.NoFocus)
        self.sidebar.setUniformItemSizes(True)
        self.sidebar.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.sidebar.verticalScrollBar().setSingleStep(appearance.SETTINGS_SCROLL_STEP)
        self.sidebar.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.sidebar.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.pages = QStackedWidget()
        self.pages.setObjectName("settingsPages")
        self.pages.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        sidebar_panel_layout.addWidget(self.sidebar)
        root.addWidget(self.sidebar_panel)
        root.addWidget(self.pages, 1)

        self._nav_rows = []
        self._nav_icons = []
        for icon_name, page_name in (
            ("general", "General"),
            ("appearance", "Appearance"),
            ("history", "History"),
            ("apps", "Excluded Apps"),
            ("support", "Support"),
            ("about", "About"),
        ):
            self._add_nav_item(icon_name, page_name)
        self.sidebar.currentRowChanged.connect(self._on_nav_changed)
        self.sidebar.setCurrentRow(0)

        general = self._new_page("General", "Choose how DockPaste behaves on your desktop.")
        general_card = self._card(general)
        self.show_on_hover = self._add_switch(
            general_card, "Show Shelf on Hover", "Reveal the shelf when you move to the configured screen edge.", show_on_hover, on_show_on_hover
        )
        self.show_on_click = self._add_switch(
            general_card,
            "Show Shelf on Click",
            "Reveal the shelf when you left-click the configured screen edge.",
            show_on_click,
            on_show_on_click,
        )
        self.show_on_hover.toggled.connect(self._update_click_setting_availability)
        self._update_click_setting_availability(show_on_hover)
        self.hide_on_paste = self._add_switch(
            general_card, "Hide Shelf After Pasting", "Dismiss the shelf after you choose a clip.", hide_on_paste, on_hide_on_paste
        )
        self.highlight_shelf_on_drag = self._add_switch(
            general_card,
            "Highlight Shelf While Dragging",
            "Show the accent border when an item can be dropped on the shelf.",
            highlight_shelf_on_drag,
            on_highlight_shelf_on_drag,
        )
        self.show_clip_type_filter = self._add_switch(
            general_card,
            "Show Clip Type Filter",
            "Show the button beside the shelf to filter Text, Link, Image, and Path clips.",
            show_clip_type_filter,
            on_show_clip_type_filter,
        )
        self.close_to_tray = self._add_switch(
            general_card, "Keep Running When Closed", "Keep clipboard monitoring active from the system tray.", close_to_tray, on_close_to_tray
        )
        self.start_with_windows = self._add_switch(
            general_card, "Start With Windows", "Open DockPaste automatically when you sign in.", start_with_windows, on_start_with_windows
        )
        self.text_preview_on_double_click = self._add_switch(
            general_card, "Preview Text on Double-Click", "Open a readable preview of copied text.", text_preview_on_double_click, on_text_preview_on_double_click
        )
        self.open_images_on_double_click = self._add_switch(
            general_card, "Open Images on Double-Click", "Open the copied image in your image viewer.", open_images_on_double_click, on_open_images_on_double_click
        )
        self.prevent_oversize_items = self._add_switch(
            general_card, "Skip Image Over 5 MB", "Keep large clipboard items out of local history.", prevent_oversize_items, on_prevent_oversize_items
        )
        self.oversize_warning = self._add_switch(
            general_card, "Warn When an Image Is Skipped", "Show a notice when an item exceeds the size limit.", show_oversize_warning, on_oversize_warning
        )
        self.oversize_warning.setEnabled(bool(prevent_oversize_items))
        self.prevent_oversize_items.toggled.connect(self._set_oversize_warning_availability)
        self._add_page(general)

        appearance_page = self._new_page("Appearance", "Adjust the shelf and the way clips are shown.")
        theme_card = self._card(appearance_page)
        theme_card_layout = theme_card.layout()
        theme_card_layout.setContentsMargins(*appearance.THEME_PICKER["card_margins"])
        theme_card_layout.setSpacing(appearance.THEME_PICKER["section_gap"])
        theme_card_layout.addWidget(self._section_heading("Themes"))
        themes_row = QHBoxLayout()
        themes_row.setSpacing(appearance.THEME_PICKER["row_spacing"])
        themes_row.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self._theme_buttons = {}
        self._theme_button_group = QButtonGroup(self)
        self._theme_button_group.setExclusive(True)
        self._theme_ids_by_index = {}
        for index, (theme_id, display_name) in enumerate(available_themes):
            option = ThemeOptionButton(
                theme_id,
                display_name,
                theme_previews.get(theme_id, {}),
                self._theme_palette,
            )
            self._theme_buttons[theme_id] = option
            self._theme_ids_by_index[index] = theme_id
            self._theme_button_group.addButton(option, index)
            themes_row.addWidget(option)
        current_theme_index = next(
            (index for index, theme_id in self._theme_ids_by_index.items() if theme_id == theme_name),
            0,
        )
        if self._theme_button_group.button(current_theme_index):
            self._theme_button_group.button(current_theme_index).setChecked(True)
        self._theme_button_group.idClicked.connect(
            lambda index: on_theme(self._theme_ids_by_index[index])
        )
        theme_card_layout.addLayout(themes_row)
        theme_card_layout.addSpacing(appearance.THEME_PICKER["accent_section_gap"])
        theme_card_layout.addWidget(self._section_heading("Accent Color"))
        accents_row = QHBoxLayout()
        accents_row.setSpacing(appearance.ACCENT_PICKER["row_spacing"])
        accents_row.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self._accent_buttons = {}
        self._accent_button_group = QButtonGroup(self)
        self._accent_button_group.setExclusive(True)
        self._accent_colors_by_index = {}
        for index, color in enumerate(accent_options):
            label = (
                appearance.ACCENT_LABELS[index]
                if index < len(appearance.ACCENT_LABELS)
                else f"Accent {index + 1}"
            )
            option = AccentColorButton(color, self._theme_palette, label)
            self._accent_buttons[color.lower()] = option
            self._accent_colors_by_index[index] = color
            self._accent_button_group.addButton(option, index)
            accents_row.addWidget(option)
        selected_accent_index = next(
            (index for index, color in self._accent_colors_by_index.items()
             if color.lower() == self._accent_color.lower()),
            0,
        )
        if self._accent_button_group.button(selected_accent_index):
            self._accent_button_group.button(selected_accent_index).setChecked(True)
        self._accent_button_group.idClicked.connect(
            lambda index: self._select_accent_color(self._accent_colors_by_index[index], on_accent_color)
        )
        theme_card_layout.addLayout(accents_row)

        shelf_position_card = self._card(appearance_page)
        shelf_position_card.layout().setContentsMargins(
            *appearance.SHELF_POSITION_PICKER["card_margins"]
        )
        shelf_position_card.layout().setSpacing(
            appearance.SHELF_POSITION_PICKER["section_gap"]
        )
        shelf_position_card.layout().addWidget(self._section_heading("Shelf Position"))
        position_row = QHBoxLayout()
        position_row.setSpacing(appearance.SHELF_POSITION_PICKER["row_spacing"])
        position_row.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self._shelf_position_buttons = {}
        self._shelf_position_button_group = QButtonGroup(self)
        self._shelf_position_button_group.setExclusive(True)
        self._shelf_positions_by_index = {0: "Top", 1: "Bottom"}
        for index, position in self._shelf_positions_by_index.items():
            option = ShelfPositionButton(position, self._theme_palette)
            option.setChecked(position == shelf_position)
            self._shelf_position_buttons[position] = option
            self._shelf_position_button_group.addButton(option, index)
            position_row.addWidget(option)
        self._shelf_position_button_group.idClicked.connect(
            lambda index: on_shelf_position(self._shelf_positions_by_index[index])
        )
        shelf_position_card.layout().addLayout(position_row)

        appearance_card = self._card(appearance_page)
        self.show_clip_indexes = self._add_switch(
            appearance_card, "Show Clip Indexes", "Display the keyboard index on each clip.", show_clip_indexes, on_show_clip_indexes
        )
        self.color_preview = self._add_switch(
            appearance_card, "Show Color Previews", "Show a swatch for copied color values.", color_preview_enabled, on_color_preview
        )
        self.shelf_toggle_shortcut = ShortcutCaptureButton(shelf_toggle_shortcut)
        self.shelf_toggle_shortcut.shortcutChanged.connect(on_shelf_toggle_shortcut)
        self._add_control_row(
            appearance_card,
            "Pin/Unpin Shelf Shortcut",
            "Click the shortcut, then press a key combination to change it.",
            self.shelf_toggle_shortcut,
        )
        self.clip_scroll_speed = self._spin(
            clip_scroll_speed,
            CHIP_SCROLL_SPEED_MIN,
            CHIP_SCROLL_SPEED_MAX,
            "×",
        )
        self.clip_scroll_speed.valueChanged.connect(on_clip_scroll_speed)
        self._add_control_row(
            appearance_card,
            "Clip Scroll Speed",
            "Adjust how far the shelf scrolls with each mouse wheel movement.",
            self.clip_scroll_speed,
        )

        sizing_card = self._card(appearance_page)
        self.chip_min_width = self._spin(chip_min_width, CHIP_WIDTH_MIN_LIMIT, CHIP_WIDTH_MAX_LIMIT, " px")
        self.chip_min_width.valueChanged.connect(on_chip_min_width)
        self._add_control_row(sizing_card, "Minimum Clip Width", "Smallest width used for a shelf clip.", self.chip_min_width)
        self.chip_max_width = self._spin(chip_max_width, CHIP_WIDTH_MIN_LIMIT, CHIP_WIDTH_MAX_LIMIT, " px")
        self.chip_max_width.valueChanged.connect(on_chip_max_width)
        self._add_control_row(sizing_card, "Maximum Clip Width", "Longest width used before clip text is shortened.", self.chip_max_width)
        self.shelf_width_ratio = SettingsDoubleSpinBox()
        self.shelf_width_ratio.setRange(SHELF_WIDTH_RATIO_MIN, SHELF_WIDTH_RATIO_MAX)
        self.shelf_width_ratio.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        self.shelf_width_ratio.setDecimals(appearance.SHELF_WIDTH_DECIMALS)
        self.shelf_width_ratio.setSingleStep(appearance.SHELF_WIDTH_STEP)
        self.shelf_width_ratio.setValue(shelf_width_ratio)
        self.shelf_width_ratio.valueChanged.connect(on_shelf_width_ratio)
        self._add_control_row(sizing_card, "Shelf Width", "Shelf width as a proportion of the screen.", self.shelf_width_ratio)
        self.shelf_top_margin = self._spin(shelf_top_margin, 0, 20, " px")
        self.shelf_top_margin.valueChanged.connect(on_shelf_top_margin)
        self._add_control_row(
            sizing_card,
            "Shelf Edge Margin",
            "Set the shelf's distance from the screen edge (0–20 px).",
            self.shelf_top_margin,
        )
        self._add_page(appearance_page)

        history = self._new_page("History", "Manage saved clipboard history.")
        history_card = self._card(history)
        self.history_dates = list(history_dates) or [selected_history_date]
        date_control = QWidget()
        date_layout = QVBoxLayout(date_control)
        date_layout.setContentsMargins(0, 0, 0, 0)
        date_layout.setSpacing(4)
        self.history_date_label = QLabel()
        self.history_date_label.setObjectName("browseDateValue")
        self.history_date_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.history_date_slider = HistoryDateSlider(self._theme_palette)
        self.history_date_slider.setObjectName("historyDateSlider")
        self.history_date_slider.setRange(0, max(0, len(self.history_dates) - 1))
        self.history_date_slider.setTracking(True)
        selected_index = self.history_dates.index(selected_history_date) if selected_history_date in self.history_dates else 0
        self.history_date_slider.setValue(selected_index)
        self._update_history_date_label(selected_index)
        self.history_date_slider.valueChanged.connect(
            lambda index: (self._update_history_date_label(index), on_history_date(self.history_dates[index]))
        )
        date_layout.addWidget(self.history_date_label)
        date_layout.addWidget(self.history_date_slider)
        date_row = QWidget()
        date_row_layout = QVBoxLayout(date_row)
        date_row_layout.setContentsMargins(0, 18, 0, 18)
        date_row_layout.setSpacing(2)
        date_title = QLabel("Browse Copy Date")
        date_title.setObjectName("browseDateTitle")
        date_description = QLabel("Adjust slider and see the copied history.")
        date_description.setObjectName("browseDateDescription")
        date_heading = QWidget()
        date_heading_layout = QHBoxLayout(date_heading)
        date_heading_layout.setContentsMargins(0, 0, 0, 0)
        date_heading_layout.setSpacing(appearance.SETTING_FEATURE_ICON_SPACING)
        date_heading_layout.addWidget(
            self._feature_icon("Browse Copy Date"),
            0,
            Qt.AlignmentFlag.AlignTop,
        )
        date_heading_text = QVBoxLayout()
        date_heading_text.setContentsMargins(0, 0, 0, 0)
        date_heading_text.setSpacing(appearance.SETTING_TEXT_SPACING)
        date_heading_text.addWidget(date_title)
        date_heading_text.addWidget(date_description)
        date_heading_layout.addLayout(date_heading_text, 1)
        date_row_layout.addWidget(date_heading)
        date_row_layout.addSpacing(2)
        date_row_layout.addWidget(date_control)
        self._add_row(history_card, date_row)
        self.history_retention_days = self._spin(
            history_retention_days,
            CLIPBOARD_HISTORY_RETENTION_MIN_DAYS,
            CLIPBOARD_HISTORY_RETENTION_MAX_DAYS,
            " days",
        )
        self.history_retention_days.valueChanged.connect(on_history_retention_days)
        self._add_control_row(history_card, "Keep History For", "Older clips are removed automatically.", self.history_retention_days)
        self.clear_history_button = QPushButton("Clear All History")
        self.clear_history_button.setObjectName("clearHistoryButton")
        self.clear_history_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.clear_history_button.clicked.connect(
            lambda: self._confirm_clear_history(on_clear_all_history)
        )
        self._add_control_row(
            history_card,
            "Clear All History",
            "Permanently delete every saved clip and stored image.",
            self.clear_history_button,
        )
        self.history_loading_status = QWidget()
        loading_layout = QHBoxLayout(self.history_loading_status)
        loading_layout.setContentsMargins(4, 4, 0, 4)
        loading_layout.setSpacing(10)
        self.history_loading_ripple = LoadingRipple(self._theme_palette["accent"], 28)
        loading_label = QLabel("Loading clips…")
        loading_label.setObjectName("settingDescription")
        loading_layout.addWidget(self.history_loading_ripple)
        loading_layout.addWidget(loading_label)
        loading_layout.addStretch(1)
        history.layout().addWidget(self.history_loading_status)
        self.set_history_loading(history_loading)
        self._add_page(history)

        excluded_apps_page = self._new_page(
            "Excluded Apps",
            "Choose which apps DockPaste should ignore when they copy content.",
        )
        self.excluded_apps_search = QLineEdit()
        self.excluded_apps_search.setObjectName("excludedAppsSearch")
        self.excluded_apps_search.setPlaceholderText("Search installed apps")
        self.excluded_apps_search.setAccessibleName("Search installed apps to exclude")
        self.excluded_apps_search_field = QFrame()
        self.excluded_apps_search_field.setObjectName("excludedAppsSearchField")
        search_field_layout = QHBoxLayout(self.excluded_apps_search_field)
        search_field_layout.setContentsMargins(18, 0, 10, 0)
        search_field_layout.setSpacing(8)
        search_field_layout.addWidget(self._feature_icon("Search installed apps"))
        search_field_layout.addWidget(self.excluded_apps_search, 1)
        self.excluded_apps_clear_button = QToolButton()
        self.excluded_apps_clear_button.setObjectName("excludedAppsClearButton")
        self.excluded_apps_clear_button.setText("×")
        self.excluded_apps_clear_button.setFixedSize(30, 30)
        self.excluded_apps_clear_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.excluded_apps_clear_button.setAccessibleName("Clear app search")
        self.excluded_apps_clear_button.setVisible(False)
        self.excluded_apps_clear_button.clicked.connect(self.excluded_apps_search.clear)
        self.excluded_apps_search.textChanged.connect(
            lambda text: self.excluded_apps_clear_button.setVisible(bool(text))
        )
        search_field_layout.addWidget(self.excluded_apps_clear_button)
        excluded_apps_page.layout().addWidget(self.excluded_apps_search_field)
        divider = QFrame()
        divider.setObjectName("excludedAppsDivider")
        divider.setFixedHeight(1)
        excluded_apps_page.layout().addSpacing(18)
        excluded_apps_page.layout().addWidget(divider)
        excluded_apps_page.layout().addSpacing(18)

        self._app_icon_provider = QFileIconProvider()
        self._available_apps_by_executable = {
            str(app.get("executable", "")).strip().casefold(): app
            for app in available_apps
            if str(app.get("executable", "")).strip()
        }
        selected_executables = {
            str(executable).strip().casefold()
            for executable in excluded_apps
            if str(executable).strip()
        }
        self._excluded_executables = selected_executables

        self.excluded_apps_results = QListWidget()
        self.excluded_apps_results.setObjectName("excludedAppsResults")
        self.excluded_apps_results.setIconSize(QSize(28, 28))
        self.excluded_apps_results.setMaximumHeight(250)
        self.excluded_apps_results.setVerticalScrollMode(
            QAbstractItemView.ScrollMode.ScrollPerPixel
        )
        self.excluded_apps_results.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )
        self.excluded_apps_results.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )
        self._loaded_excluded_result_icons = set()
        for app in sorted(
            self._available_apps_by_executable.values(),
            key=lambda item: (
                str(item["name"]).casefold(),
                str(item["executable"]).casefold(),
            ),
        ):
            executable = str(app["executable"]).strip().casefold()
            item = QListWidgetItem(str(app["name"]))
            item.setData(Qt.ItemDataRole.UserRole, executable)
            self.excluded_apps_results.addItem(item)
        self.excluded_apps_page_layout = excluded_apps_page.layout()
        self.excluded_apps_page_layout.addWidget(self.excluded_apps_results)
        self.excluded_apps_empty = QLabel()
        self.excluded_apps_empty.setObjectName("settingDescription")
        self.excluded_apps_empty.setWordWrap(True)
        self.excluded_apps_page_layout.addWidget(self.excluded_apps_empty)
        self.excluded_apps_page_layout.addSpacing(12)
        self.excluded_apps_rows = QWidget()
        self.excluded_apps_rows.setObjectName("excludedAppsRows")
        self.excluded_apps_rows_layout = QVBoxLayout(self.excluded_apps_rows)
        self.excluded_apps_rows_layout.setContentsMargins(0, 0, 0, 0)
        self.excluded_apps_rows_layout.setSpacing(12)
        self.excluded_apps_page_layout.addWidget(self.excluded_apps_rows)
        self.excluded_apps_page_layout.addStretch(1)
        self._on_excluded_apps = on_excluded_apps
        self.excluded_apps_search.textChanged.connect(self._filter_excluded_apps)
        self.excluded_apps_results.itemClicked.connect(self._add_excluded_app)
        self._render_excluded_apps()
        self._filter_excluded_apps("")
        self._add_page(excluded_apps_page)

        support = self._new_page("Support", "Support DockPaste and help the project grow.")
        support_card = self._card(support)
        support_links = (
            (
                "Buy Me a Coffee",
                "Support development with a one-time contribution.",
                "https://studio.buymeacoffee.com/dashboard",
            ),
            (
                "LinkedIn",
                "Visit LinkedIn for project updates and community news.",
                "https://www.linkedin.com/in/nishantsinghinfo",
            ),
            (
                "GitHub",
                "Explore the source, report issues, or contribute code.",
                "https://github.com/NishantSingh359/DockPaste",
            ),
        )
        for title, description, url in support_links:
            link_button = QPushButton("Open")
            link_button.setObjectName("supportLinkButton")
            link_button.setCursor(Qt.CursorShape.PointingHandCursor)
            link_button.setAccessibleName(f"Open {title}")
            link_button.clicked.connect(lambda checked=False, target=url: QDesktopServices.openUrl(QUrl(target)))
            self._add_control_row(support_card, title, description, link_button)
        self._add_page(support)

        about = self._new_page("About", "App information and project details.")
        about_card = self._card(about)
        about_header = QWidget()
        about_header_layout = QHBoxLayout(about_header)
        about_header_layout.setContentsMargins(0, 4, 0, 4)
        about_header_layout.setSpacing(18)
        app_icon = QLabel()
        app_icon.setObjectName("aboutAppIcon")
        app_icon.setFixedSize(70, 70)
        app_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        app_icon.setPixmap(QIcon(str(appearance.APP_ICON_FILE)).pixmap(52, 52))
        about_title_column = QVBoxLayout()
        about_title_column.setContentsMargins(0, 0, 0, 0)
        about_title_column.setSpacing(6)
        app_name_label = QLabel(APP_NAME)
        app_name_label.setObjectName("aboutAppName")
        version_label = QLabel(f"Version {APP_VERSION}")
        version_label.setObjectName("aboutVersionBadge")
        version_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        version_label.setFixedWidth(104)
        about_title_column.addWidget(app_name_label)
        about_title_column.addWidget(version_label, 0, Qt.AlignmentFlag.AlignLeft)
        about_header_layout.addWidget(app_icon, 0, Qt.AlignmentFlag.AlignTop)
        about_header_layout.addLayout(about_title_column, 1)
        about_card.layout().addWidget(about_header)

        description_label = QLabel(
            "Keep recent text, links, files, and images close at hand. DockPaste stores your clipboard history locally so you can quickly find and reuse what you copied."
        )
        description_label.setObjectName("settingDescription")
        description_label.setWordWrap(True)
        about_card.layout().addWidget(description_label)

        details_card = self._card(about)
        self._add_control_row(
            details_card,
            "Platform",
            "Designed for Windows desktop.",
            self._about_fact_value("Windows 10 / 11"),
        )
        self._add_control_row(
            details_card,
            "Your Data",
            "Clipboard history and settings stay on this device.",
            self._about_fact_value("Stored locally"),
        )
        source_button = QPushButton("View on GitHub")
        source_button.setObjectName("supportLinkButton")
        source_button.setCursor(Qt.CursorShape.PointingHandCursor)
        source_button.setAccessibleName("View DockPaste source on GitHub")
        source_button.clicked.connect(
            lambda: QDesktopServices.openUrl(QUrl("https://github.com/NishantSingh359/DockPaste"))
        )
        self._add_control_row(
            details_card,
            "Open Source",
            "Browse the code, report an issue, or help improve DockPaste.",
            source_button,
        )
        self._add_page(about)

        self.set_theme(theme)
        primary_screen = QApplication.primaryScreen()
        if primary_screen is not None:
            available_geometry = primary_screen.availableGeometry()
            self.setMinimumSize(
                min(appearance.WINDOW_MIN_SIZE[0], available_geometry.width()),
                min(appearance.WINDOW_MIN_SIZE[1], available_geometry.height()),
            )
            self.resize(
                min(appearance.WINDOW_SIZE[0], available_geometry.width()),
                min(appearance.WINDOW_SIZE[1], available_geometry.height()),
            )
            self.move(
                available_geometry.center().x() - self.width() // 2,
                available_geometry.center().y() - self.height() // 2,
            )

    def _update_history_date_label(self, index):
        history_date = self.history_dates[index]
        try:
            history_date = date.fromisoformat(history_date).strftime("%y-%m-%d")
        except (TypeError, ValueError):
            pass
        self.history_date_label.setText(history_date)

    def _filter_excluded_apps(self, query):
        query = str(query).strip().casefold()
        visible_count = 0
        for index in range(self.excluded_apps_results.count()):
            item = self.excluded_apps_results.item(index)
            executable = str(item.data(Qt.ItemDataRole.UserRole) or "")
            app = self._available_apps_by_executable.get(executable, {})
            name = str(app.get("name", ""))
            matches = (
                bool(query)
                and executable not in self._excluded_executables
                and (query in name.casefold() or query in executable)
            )
            if matches and executable not in self._loaded_excluded_result_icons:
                icon_path = app.get("icon_path")
                if icon_path:
                    item.setIcon(self._app_icon_provider.icon(QFileInfo(icon_path)))
                self._loaded_excluded_result_icons.add(executable)
            item.setHidden(not matches)
            visible_count += int(matches)
        self.excluded_apps_results.setVisible(bool(query and visible_count))
        show_empty = (bool(query) and visible_count == 0) or (
            not query and not self._excluded_executables
        )
        self.excluded_apps_empty.setText(
            "No apps match your search."
            if query
            else "No apps excluded yet. Search above to add an app."
        )
        self.excluded_apps_empty.setVisible(show_empty)

    def _render_excluded_apps(self):
        while self.excluded_apps_rows_layout.count():
            item = self.excluded_apps_rows_layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

        apps = [
            self._available_apps_by_executable.get(
                executable,
                {
                    "name": f"Unavailable app ({executable})",
                    "executable": executable,
                },
            )
            for executable in self._excluded_executables
        ]
        apps.sort(key=lambda app: (str(app["name"]).casefold(), str(app["executable"]).casefold()))
        for app in apps:
            executable = str(app["executable"]).casefold()
            row = QFrame()
            row.setObjectName("excludedAppRow")
            row_layout = QHBoxLayout(row)
            row_layout.setContentsMargins(16, 10, 16, 10)
            row_layout.setSpacing(14)

            icon_label = QLabel()
            icon_label.setObjectName("excludedAppIcon")
            icon_label.setFixedSize(38, 38)
            icon_path = app.get("icon_path")
            icon = (
                self._app_icon_provider.icon(QFileInfo(icon_path))
                if icon_path
                else QIcon()
            )
            if icon.isNull():
                icon_label.setObjectName("excludedAppFallbackIcon")
                icon_label.setText(str(app["name"])[:1].upper())
                icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            else:
                icon_label.setPixmap(icon.pixmap(38, 38))

            app_name = QLabel(str(app["name"]))
            app_name.setObjectName("excludedAppName")
            remove_button = QPushButton("×")
            remove_button.setObjectName("removeExcludedAppButton")
            remove_button.setFixedSize(34, 34)
            remove_button.setCursor(Qt.CursorShape.PointingHandCursor)
            remove_button.setAccessibleName(
                f"Remove {app['name']} from excluded apps"
            )
            remove_button.clicked.connect(
                lambda _checked=False, target=executable: self._remove_excluded_app(target)
            )

            row_layout.addWidget(icon_label)
            row_layout.addWidget(app_name, 1)
            row_layout.addWidget(remove_button)
            self.excluded_apps_rows_layout.addWidget(row)

    def _add_excluded_app(self, item):
        executable = str(item.data(Qt.ItemDataRole.UserRole) or "").casefold()
        if not executable or executable in self._excluded_executables:
            return
        self._excluded_executables.add(executable)
        self._render_excluded_apps()
        self._filter_excluded_apps("")
        self._on_excluded_apps(sorted(self._excluded_executables))
        self.excluded_apps_search.clear()

    def _remove_excluded_app(self, executable):
        self._excluded_executables.discard(executable)
        self._render_excluded_apps()
        self._filter_excluded_apps(self.excluded_apps_search.text())
        self._on_excluded_apps(sorted(self._excluded_executables))

    def _new_page(self, title, subtitle):
        page = QWidget()
        page.setObjectName("settingsPage")
        page.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        page_layout = QVBoxLayout(page)
        page_layout.setContentsMargins(*appearance.PAGE_MARGINS)
        page_layout.setSpacing(appearance.PAGE_SPACING)
        page_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        heading = QLabel(title)
        heading.setObjectName("pageHeading")
        page_layout.addWidget(heading)
        description = QLabel(subtitle)
        description.setObjectName("pageSubtitle")
        description.setWordWrap(True)
        page_layout.addWidget(description)
        page_layout.addSpacing(appearance.PAGE_DESCRIPTION_GAP)
        return page

    def _feature_icon(self, title):
        icon_name = appearance.SETTING_FEATURE_ICON_NAMES.get(title, "settings")
        return SettingFeatureIcon(icon_name, self._theme_palette)

    def _section_heading(self, title):
        heading = QWidget()
        layout = QHBoxLayout(heading)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(appearance.SETTING_FEATURE_ICON_SPACING)
        layout.addWidget(
            self._feature_icon(title),
            0,
            Qt.AlignmentFlag.AlignVCenter,
        )
        label = QLabel(title)
        label.setObjectName("appearanceSectionTitle")
        layout.addWidget(label, 1)
        return heading

    def _add_nav_item(self, icon_name, title):
        item = QListWidgetItem()
        item.setSizeHint(QSize(*appearance.NAV_ITEM_SIZE))
        self.sidebar.addItem(item)

        row = SettingsNavRow(self._theme_palette)
        row.setObjectName("settingsNavRow")
        row.setCursor(Qt.CursorShape.PointingHandCursor)
        row_layout = QHBoxLayout(row)
        row_layout.setContentsMargins(*appearance.NAV_ROW_MARGINS)
        row_layout.setSpacing(appearance.NAV_ROW_SPACING)
        icon = SettingsNavIcon(icon_name, self._theme_palette)
        icon.setObjectName("settingsNavIcon")
        icon.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        label = QLabel(title)
        label.setObjectName("settingsNavLabel")
        label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        label_font = QFont(
            appearance.FONT_FAMILY,
            appearance.FONT["sidebar_size"],
            appearance.FONT["sidebar_weight"],
        )
        label.setFont(label_font)
        row_layout.addWidget(icon)
        row_layout.addWidget(label, 1)
        self.sidebar.setItemWidget(item, row)
        row.clicked.connect(lambda row_index=len(self._nav_rows): self.sidebar.setCurrentRow(row_index))
        self._nav_rows.append(row)
        self._nav_icons.append(icon)

    def _on_nav_changed(self, index):
        self.pages.setCurrentIndex(index)
        for row_index, row in enumerate(self._nav_rows):
            is_active = row_index == index
            row.set_active(is_active)
            self._nav_icons[row_index].set_active(is_active)

    def _add_page(self, page):
        scroll = QScrollArea()
        scroll.setObjectName("settingsPageScroll")
        scroll.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll.verticalScrollBar().setSingleStep(appearance.SETTINGS_SCROLL_STEP)
        content = QWidget()
        content.setObjectName("settingsPageContent")
        content.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        content_layout = QHBoxLayout(content)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
        page.setMaximumWidth(appearance.SETTINGS_CONTENT_MAX_WIDTH)
        content_layout.addWidget(page)
        scroll.setWidget(content)
        self.pages.addWidget(scroll)

    @staticmethod
    def _card(page):
        card = QFrame()
        card.setObjectName("settingsCard")
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(*appearance.CARD_MARGINS)
        card_layout.setSpacing(appearance.CARD_ROW_SPACING)
        page.layout().addWidget(card)
        return card

    def _switch(self, title, checked, callback):
        checkbox = MacSwitch(self._theme_palette)
        checkbox.setObjectName("settingsSwitch")
        checkbox.setChecked(bool(checked))
        checkbox.setAccessibleName(title)
        checkbox.toggled.connect(callback)
        return checkbox

    def _add_switch(self, card, title, description, checked, callback):
        checkbox = self._switch(title, checked, callback)
        row = QWidget()
        layout = QHBoxLayout(row)
        layout.setContentsMargins(*appearance.SETTING_ROW_MARGINS)
        layout.setSpacing(0)
        text_layout = QVBoxLayout()
        text_layout.setContentsMargins(*appearance.SETTING_TEXT_MARGINS)
        text_layout.setSpacing(appearance.SETTING_TEXT_SPACING)
        label = QLabel(title)
        label.setObjectName("settingTitle")
        detail = QLabel(description)
        detail.setObjectName("settingDescription")
        detail.setWordWrap(True)
        text_layout.addWidget(label)
        text_layout.addWidget(detail)
        layout.addWidget(
            self._feature_icon(title),
            0,
            Qt.AlignmentFlag.AlignVCenter,
        )
        layout.addSpacing(appearance.SETTING_FEATURE_ICON_SPACING)
        layout.addLayout(text_layout, 1)
        layout.addSpacing(appearance.SETTING_ROW_SPACING)
        layout.addWidget(checkbox, 0, Qt.AlignVCenter)
        self._add_row(card, row)
        return checkbox

    @staticmethod
    def _add_row(card, row):
        if card.layout().count():
            separator = QFrame()
            separator.setObjectName("rowSeparator")
            separator.setFixedHeight(appearance.ROW_SEPARATOR_HEIGHT)
            card.layout().addWidget(separator)
        card.layout().addWidget(row)

    def _add_control_row(self, card, title, description, control):
        row = QWidget()
        layout = QHBoxLayout(row)
        layout.setContentsMargins(*appearance.SETTING_ROW_MARGINS)
        layout.setSpacing(0)
        text_layout = QVBoxLayout()
        text_layout.setContentsMargins(*appearance.SETTING_TEXT_MARGINS)
        text_layout.setSpacing(appearance.SETTING_TEXT_SPACING)
        label = QLabel(title)
        label.setObjectName("settingTitle")
        detail = QLabel(description)
        detail.setObjectName("settingDescription")
        detail.setWordWrap(True)
        text_layout.addWidget(label)
        text_layout.addWidget(detail)
        layout.addWidget(
            self._feature_icon(title),
            0,
            Qt.AlignmentFlag.AlignVCenter,
        )
        layout.addSpacing(appearance.SETTING_FEATURE_ICON_SPACING)
        layout.addLayout(text_layout, 1)
        layout.addSpacing(appearance.SETTING_ROW_SPACING)
        control.setMinimumWidth(appearance.CONTROL_MIN_WIDTH)
        layout.addWidget(control, 0, Qt.AlignVCenter)
        self._add_row(card, row)

    @staticmethod
    def _spin(value, minimum, maximum, suffix=""):
        spin = SettingsSpinBox()
        spin.setRange(minimum, maximum)
        spin.setButtonSymbols(QSpinBox.ButtonSymbols.NoButtons)
        spin.setSuffix(suffix)
        spin.setValue(value)
        return spin

    @staticmethod
    def _about_fact_value(text):
        value = QLabel(text)
        value.setObjectName("aboutFactValue")
        value.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        return value

    def set_theme(self, theme):
        # Settings share the active theme's colors while keeping their own layout.
        p = {**self._theme_palette, **(theme or {}).get("settings", {})}
        self._theme_palette = p
        if hasattr(self, "history_date_slider"):
            self.history_date_slider.set_palette(p)
        for row in self.findChildren(SettingsNavRow):
            row.set_colors(QColor(p["accent"]), QColor(p["surface_hover"]), QColor(p["text"]))
        for icon in self.findChildren(SettingsNavIcon):
            icon.set_colors(QColor(p["accent"]), QColor(p["white"]))
        for icon in self.findChildren(SettingFeatureIcon):
            icon.set_color(QColor(p["text"]))
        for switch in self.findChildren(MacSwitch):
            switch.set_colors(
                QColor(p["accent"]),
                QColor(p["switch_off"]),
                QColor(p["switch_off_border"]),
                QColor(p["white"]),
                QColor(p["switch_disabled"]),
            )
            switch._disabled_thumb_color = QColor(p["disabled_thumb"])
        if hasattr(self, "history_loading_ripple"):
            self.history_loading_ripple.set_color(p["accent"])
        selected_theme = (theme or {}).get("name")
        for theme_id, button in self._theme_buttons.items():
            button.set_palette(p, self._theme_previews.get(theme_id, {}))
            button.setChecked(theme_id == selected_theme)
        for button in self._accent_buttons.values():
            button.set_palette(p)
        for button in self._shelf_position_buttons.values():
            button.set_palette(p)
        self.setWindowTitle(appearance.WINDOW_TITLE)
        stylesheet = appearance.settings_stylesheet(p)
        self.setStyleSheet(stylesheet)
        self.ensurePolished()
        for widget in self.findChildren(QWidget):
            widget.style().unpolish(widget)
            widget.style().polish(widget)
            widget.update()
        self.update()

    def set_history_loading(self, loading):
        if hasattr(self, "history_loading_status"):
            self.history_loading_status.setVisible(bool(loading))

    def _update_click_setting_availability(self, hover_enabled):
        click_enabled = not bool(hover_enabled)
        self.show_on_click.setEnabled(click_enabled)

    def _select_accent_color(self, color, callback):
        self._accent_color = color
        for value, button in self._accent_buttons.items():
            button.setChecked(value == color.lower())
        callback(color)

    def _set_oversize_warning_availability(self, prevention_enabled):
        self.oversize_warning.setEnabled(bool(prevention_enabled))
        if not prevention_enabled and self.oversize_warning.isChecked():
            self.oversize_warning.setChecked(False)

    def _confirm_clear_history(self, callback):
        dialog = QDialog(self)
        dialog.setObjectName("clearHistoryDialog")
        dialog.setWindowTitle("Clear All History")
        dialog.setWindowIcon(self.windowIcon())
        dialog.setWindowFlag(Qt.WindowType.WindowContextHelpButtonHint, False)
        dialog.setFixedWidth(400)

        layout = QVBoxLayout(dialog)
        layout.setContentsMargins(24, 22, 24, 20)
        layout.setSpacing(18)

        header = QHBoxLayout()
        header.setSpacing(14)
        warning_icon = QLabel("!")
        warning_icon.setObjectName("clearHistoryWarningIcon")
        warning_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        warning_icon.setFixedSize(42, 42)
        header.addWidget(warning_icon, 0, Qt.AlignmentFlag.AlignTop)

        message_layout = QVBoxLayout()
        message_layout.setSpacing(5)
        title = QLabel("Clear saved clips and images?")
        title.setObjectName("clearHistoryTitle")
        description = QLabel(
            "This permanently deletes all saved history.\n"
            "You can’t undo this action."
        )
        description.setObjectName("clearHistoryDescription")
        description.setWordWrap(True)
        message_layout.addWidget(title)
        message_layout.addWidget(description)
        header.addLayout(message_layout, 1)
        layout.addLayout(header)

        divider = QFrame()
        divider.setObjectName("clearHistoryDivider")
        divider.setFixedHeight(1)
        layout.addWidget(divider)

        buttons = QHBoxLayout()
        buttons.setSpacing(10)
        buttons.addStretch(1)
        cancel_button = QPushButton("Cancel")
        cancel_button.setObjectName("cancelClearButton")
        clear_button = QPushButton("Clear All History")
        clear_button.setObjectName("confirmClearButton")
        buttons.addWidget(cancel_button)
        buttons.addWidget(clear_button)
        layout.addLayout(buttons)

        cancel_button.clicked.connect(dialog.reject)
        clear_button.clicked.connect(dialog.accept)
        cancel_button.setDefault(True)
        dialog.setStyleSheet(appearance.confirmation_stylesheet(self._theme_palette))
        if dialog.exec() == QDialog.DialogCode.Accepted:
            callback()


class MacSwitch(QCheckBox):
    """Compact track-and-thumb switch drawn in the macOS settings style."""

    def __init__(self, palette, parent=None):
        super().__init__(parent)
        self._on_color = QColor(palette["accent"])
        self._off_color = QColor(palette["switch_off"])
        self._border_color = QColor(palette["switch_off_border"])
        self._thumb_color = QColor(palette["white"])
        self._disabled_color = QColor(palette["switch_disabled"])
        self._disabled_thumb_color = QColor(palette["disabled_thumb"])
        self.setFixedSize(*appearance.SWITCH_SIZE)
        self._thumb_position = float(appearance.SWITCH_THUMB_X["off"])
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self._thumb_animation = QPropertyAnimation(self, b"thumbPosition", self)
        self._thumb_animation.setDuration(appearance.SWITCH_ANIMATION_MS)
        self._thumb_animation.setEasingCurve(QEasingCurve.Type.OutCubic)
        self.toggled.connect(self._animate_thumb)

    def set_colors(self, on_color, off_color, border_color, thumb_color, disabled_color):
        self._on_color = on_color
        self._off_color = off_color
        self._border_color = border_color
        self._thumb_color = thumb_color
        self._disabled_color = disabled_color
        self.update()

    @Property(float)
    def thumbPosition(self):
        return self._thumb_position

    @thumbPosition.setter
    def thumbPosition(self, position):
        self._thumb_position = float(position)
        self.update()

    def _animate_thumb(self, checked):
        self._thumb_animation.stop()
        self._thumb_animation.setStartValue(self._thumb_position)
        thumb_key = "on" if checked else "off"
        self._thumb_animation.setEndValue(appearance.SWITCH_THUMB_X[thumb_key])
        self._thumb_animation.start()

    def hitButton(self, position):
        # QCheckBox's default hit area is based on its (empty) text/indicator.
        # The full capsule should respond, including clicks around the thumb.
        return self.rect().contains(position)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        track = self.rect().adjusted(
            appearance.SWITCH_INSET,
            appearance.SWITCH_INSET,
            -appearance.SWITCH_INSET,
            -appearance.SWITCH_INSET,
        )
        if self.isEnabled():
            track_color = self._on_color if self.isChecked() else self._off_color
            border_color = self._on_color if self.isChecked() else self._border_color
            thumb_color = self._thumb_color
        else:
            track_color = self._disabled_color
            border_color = self._border_color
            thumb_color = self._disabled_thumb_color
        painter.setPen(QPen(border_color, appearance.SWITCH_BORDER_WIDTH))
        painter.setBrush(track_color)
        painter.drawRoundedRect(track, appearance.SWITCH_TRACK_RADIUS, appearance.SWITCH_TRACK_RADIUS)
        thumb_x = round(self._thumb_position)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(thumb_color)
        thumb_size = appearance.SWITCH_THUMB_SIZE
        thumb_y = (self.height() - thumb_size) // 2
        painter.drawEllipse(thumb_x, thumb_y, thumb_size, thumb_size)
