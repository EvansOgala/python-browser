from __future__ import annotations

from PySide6.QtGui import QPalette
from PySide6.QtWidgets import QApplication


THEMES = {
    "dark": {
        "window": "#1f2326",
        "surface": "#15191c",
        "panel": "#111518",
        "sidebar": "#121619",
        "border": "#343a40",
        "text": "#f0f2f4",
        "muted": "#a8b0b8",
        "accent": "#d90404",
        "accent_hover": "#ef2424",
        "selection": "#2f6fdb",
        "input": "#101417",
    },
    "light": {
        "window": "#eef1f4",
        "surface": "#ffffff",
        "panel": "#f7f8fa",
        "sidebar": "#e7ebef",
        "border": "#cbd2da",
        "text": "#1d2329",
        "muted": "#64707c",
        "accent": "#d90404",
        "accent_hover": "#bd0303",
        "selection": "#2f6fdb",
        "input": "#ffffff",
    },
    "nord": {
        "window": "#242933",
        "surface": "#2e3440",
        "panel": "#303846",
        "sidebar": "#202630",
        "border": "#454e5e",
        "text": "#eceff4",
        "muted": "#aab4c4",
        "accent": "#88c0d0",
        "accent_hover": "#9bd2e2",
        "selection": "#455c73",
        "input": "#252c37",
    },
    "sunset": {
        "window": "#241b24",
        "surface": "#30232e",
        "panel": "#392832",
        "sidebar": "#1e1720",
        "border": "#59404b",
        "text": "#fff0e8",
        "muted": "#c7a9a1",
        "accent": "#ff8a5b",
        "accent_hover": "#ffa078",
        "selection": "#70464b",
        "input": "#241c25",
    },
    "forest": {
        "window": "#19231f",
        "surface": "#202e28",
        "panel": "#26372f",
        "sidebar": "#151e1a",
        "border": "#3d5548",
        "text": "#e8f2e9",
        "muted": "#a6bdab",
        "accent": "#75c69a",
        "accent_hover": "#8bd9ae",
        "selection": "#365b49",
        "input": "#1b2821",
    },
}


def apply_qt_theme(app: QApplication, theme_name: str):
    theme = THEMES.get(theme_name, THEMES["dark"])
    palette = app.palette()
    palette.setColor(QPalette.ColorRole.Window, theme["window"])
    palette.setColor(QPalette.ColorRole.WindowText, theme["text"])
    palette.setColor(QPalette.ColorRole.Base, theme["input"])
    palette.setColor(QPalette.ColorRole.AlternateBase, theme["panel"])
    palette.setColor(QPalette.ColorRole.Text, theme["text"])
    palette.setColor(QPalette.ColorRole.Button, theme["panel"])
    palette.setColor(QPalette.ColorRole.ButtonText, theme["text"])
    palette.setColor(QPalette.ColorRole.Highlight, theme["selection"])
    palette.setColor(QPalette.ColorRole.HighlightedText, "#ffffff")
    app.setPalette(palette)
    app.setStyleSheet(_stylesheet(theme))


def _stylesheet(theme: dict[str, str]) -> str:
    return f"""
QWidget#appRoot {{
    background: {theme["window"]};
    color: {theme["text"]};
    font-size: 14px;
}}

QFrame#sidebar {{
    background: {theme["sidebar"]};
    border-right: 1px solid {theme["border"]};
}}

QFrame#sidebarLine {{
    color: {theme["border"]};
    background: {theme["border"]};
    max-height: 1px;
}}

QWidget#content {{
    background: {theme["window"]};
}}

QLabel#brandTitle {{
    color: {theme["text"]};
    font-size: 22px;
    font-weight: 700;
    padding: 8px 6px 14px 6px;
}}

QLabel#pageTitle {{
    color: {theme["text"]};
    font-size: 28px;
    font-weight: 700;
}}

QLabel#mutedText,
QLabel#sidebarLabel,
QLabel#statusLabel,
QLabel#rowMeta,
QLabel#rowDetail {{
    color: {theme["muted"]};
}}

QLabel#rowTitle {{
    color: {theme["text"]};
    font-weight: 700;
}}

QLabel#fieldLabel {{
    color: {theme["muted"]};
    font-size: 12px;
    font-weight: 600;
}}

QFrame#panel {{
    background: {theme["panel"]};
    border: 1px solid {theme["border"]};
    border-radius: 12px;
}}

QLineEdit,
QComboBox {{
    background: {theme["input"]};
    color: {theme["text"]};
    border: 1px solid {theme["border"]};
    border-radius: 8px;
    min-height: 36px;
    padding: 5px 11px;
}}

QLineEdit:focus,
QComboBox:focus {{
    border-color: {theme["selection"]};
}}

QPushButton {{
    background: {theme["panel"]};
    color: {theme["text"]};
    border: 1px solid {theme["border"]};
    border-radius: 8px;
    min-height: 36px;
    padding: 6px 14px;
    font-weight: 600;
}}

QPushButton:hover {{
    border-color: {theme["muted"]};
}}

QPushButton[primary="true"] {{
    background: {theme["accent"]};
    border-color: {theme["accent"]};
    color: #ffffff;
    font-weight: 600;
}}

QPushButton[primary="true"]:hover {{
    background: {theme["accent_hover"]};
    border-color: {theme["accent_hover"]};
}}

QPushButton#navButton {{
    text-align: left;
    background: transparent;
    border: 0;
    border-radius: 8px;
    padding: 9px 12px;
}}

QPushButton#navButton:hover {{
    background: {theme["panel"]};
}}

QPushButton#navButton:checked {{
    background: {theme["accent"]};
    color: #ffffff;
    font-weight: 600;
}}

QListWidget#resultList {{
    background: transparent;
    border: 0;
    outline: 0;
}}

QListWidget#resultList::item {{
    background: transparent;
    border: 0;
}}

QListWidget#resultList::item:selected {{
    background: {theme["selection"]};
    border-radius: 6px;
}}

QFrame#resultRow {{
    background: {theme["surface"]};
    border: 1px solid {theme["border"]};
    border-radius: 10px;
}}

QFrame#resultRow:hover {{
    border-color: {theme["muted"]};
}}

QProgressBar#downloadProgress {{
    background: {theme["panel"]};
    border: 0;
    border-radius: 4px;
    height: 8px;
    text-align: center;
}}

QProgressBar#downloadProgress::chunk {{
    background: {theme["accent"]};
    border-radius: 4px;
}}

QProgressBar#downloadProgress[complete="true"]::chunk {{
    background: #48b883;
}}

QLabel#eyebrow {{
    color: {theme["accent"]};
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
}}

QLabel#emptyState {{
    color: {theme["muted"]};
    padding: 28px;
}}

QScrollBar:vertical {{
    background: transparent;
    width: 10px;
    margin: 2px;
}}

QScrollBar::handle:vertical {{
    background: {theme["border"]};
    border-radius: 5px;
}}

QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {{
    height: 0;
}}

QMainWindow,
QWidget#content,
#content {{ background: {theme["window"]}; }}

QFrame#sidebar,
#sidebar,
QTabWidget#sidebar {{
    background: {theme["sidebar"]};
    color: {theme["text"]};
    border-color: {theme["border"]};
}}

QFrame#panel,
QGroupBox {{
    background: {theme["panel"]};
    color: {theme["text"]};
    border: 1px solid {theme["border"]};
    border-radius: 12px;
    margin-top: 10px;
    padding: 10px;
}}

QGroupBox::title {{ subcontrol-origin: margin; left: 10px; padding: 0 5px; }}

QLineEdit,
QSpinBox,
QDoubleSpinBox,
QComboBox,
QTextEdit,
QPlainTextEdit,
QListWidget,
QTreeWidget,
QTableWidget {{
    background: {theme["input"]};
    color: {theme["text"]};
    border: 1px solid {theme["border"]};
    border-radius: 8px;
    min-height: 34px;
    padding: 5px 9px;
    selection-background-color: {theme["selection"]};
}}

QPushButton,
QToolButton {{
    background: {theme["panel"]};
    color: {theme["text"]};
    border: 1px solid {theme["border"]};
    border-radius: 8px;
    min-height: 34px;
    padding: 6px 13px;
    font-weight: 600;
}}

QPushButton:hover,
QToolButton:hover {{ border-color: {theme["muted"]}; }}

QPushButton#accent,
QPushButton#primary,
QPushButton[primary="true"] {{
    background: {theme["accent"]};
    border-color: {theme["accent"]};
    color: #ffffff;
}}

QPushButton#nav,
QPushButton#navButton {{ text-align: left; }}
QPushButton#nav:checked,
QPushButton#navButton:checked {{ background: {theme["accent"]}; color: #ffffff; }}

QListWidget::item,
QTreeWidget::item {{ border-radius: 8px; padding: 8px; }}
QListWidget::item:selected,
QTreeWidget::item:selected {{ background: {theme["selection"]}; color: {theme["text"]}; }}

QTabWidget::pane {{ background: {theme["panel"]}; border: 1px solid {theme["border"]}; border-radius: 8px; }}
QTabBar::tab {{ background: {theme["sidebar"]}; color: {theme["muted"]}; border-radius: 8px; padding: 8px 12px; margin: 2px; }}
QTabBar::tab:selected {{ background: {theme["accent"]}; color: #ffffff; }}

QLabel#brand,
QLabel#brandTitle {{ color: {theme["text"]}; font-size: 22px; font-weight: 700; }}
QLabel#subtitle,
QLabel#status,
QLabel#summary {{ color: {theme["muted"]}; }}

QProgressBar {{ background: {theme["panel"]}; border: 1px solid {theme["border"]}; border-radius: 5px; text-align: center; }}
QProgressBar::chunk {{ background: {theme["accent"]}; border-radius: 5px; }}
"""
