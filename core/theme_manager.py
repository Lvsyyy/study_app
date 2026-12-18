from PySide6.QtWidgets import QApplication

# The stylesheet is large and only depends on the palette name, so it is built
# once per theme instead of on every settings change.
_STYLESHEETS: dict[str, str] = {}

PALETTES = {
    "Rose Pine": {
        "bg": "#191724", "panel": "#1f1d2e", "card": "#26233a",
        "raised": "#2a273f", "text": "#e0def4", "muted": "#908caa",
        "accent": "#eb6f92", "accent_hover": "#f08aa8",
        "border": "#393552", "good": "#9ccfd8", "bad": "#eb6f92",
        "gold": "#f6c177", "gridline": "#524f6a",
        "heat": ["#26233a", "#52445d", "#9a647c", "#d18b75", "#ebbcba"],
    },
    "Catppuccin Mocha": {
        "bg": "#1e1e2e", "panel": "#181825", "card": "#313244",
        "raised": "#45475a", "text": "#cdd6f4", "muted": "#a6adc8",
        "accent": "#cba6f7", "accent_hover": "#d9b8ff",
        "border": "#45475a", "good": "#a6e3a1", "bad": "#f38ba8",
        "gold": "#f9e2af", "gridline": "#585b70",
        "heat": ["#313244", "#51466b", "#8064a5", "#c17b9e", "#f5c2e7"],
    },
    "Dracula": {
        "bg": "#282a36", "panel": "#21222c", "card": "#343746",
        "raised": "#44475a", "text": "#f8f8f2", "muted": "#aab0c0",
        "accent": "#bd93f9", "accent_hover": "#d0adff",
        "border": "#44475a", "good": "#50fa7b", "bad": "#ff79c6",
        "gold": "#ffb86c", "gridline": "#6272a4",
        "heat": ["#343746", "#55466f", "#8660a8", "#c078a1", "#ffb86c"],
    },
}


class ThemeManager:
    @staticmethod
    def palette(name):
        return PALETTES.get(name, PALETTES["Rose Pine"])

    @classmethod
    def apply(cls, app: QApplication, name: str):
        key = name if name in PALETTES else "Rose Pine"
        stylesheet = _STYLESHEETS.get(key)
        if stylesheet is None:
            stylesheet = cls._stylesheet(key)
            _STYLESHEETS[key] = stylesheet
        app.setStyleSheet(stylesheet)

    @staticmethod
    def _stylesheet(name: str) -> str:
        p = PALETTES[name]
        return f"""
            * {{ color: {p['text']}; font-family: 'Inter', 'Noto Sans', sans-serif; font-size: 13px; }}
            QMainWindow, QDialog {{ background: {p['bg']}; }}
            QWidget#Sidebar {{ background: {p['panel']}; }}
            QWidget#Page {{ background: {p['bg']}; }}
            QFrame[role="card"] {{ background: {p['card']}; border: 1px solid {p['border']}; border-radius: 12px; }}
            QLabel {{ background: transparent; }}
            QLabel[muted="true"] {{ color: {p['muted']}; }}
            QLabel[role="title"] {{ font-size: 27px; font-weight: 800; }}
            QLabel[role="section"] {{ font-size: 16px; font-weight: 700; }}
            QLabel[role="stat"] {{ font-size: 25px; font-weight: 800; }}
            QLabel[role="question"] {{ font-size: 19px; font-weight: 600; }}
            QLabel[role="brand"] {{ font-size: 18px; font-weight: 800; padding: 0 8px 20px 8px; }}
            QLabel[role="caption"] {{ font-size: 10px; font-weight: 700; padding: 20px 8px 5px; color: {p['muted']}; }}
            QLabel[state="good"] {{ color: {p['good']}; font-weight: 700; }}
            QLabel[state="bad"] {{ color: {p['bad']}; font-weight: 700; }}
            QPushButton {{ background: {p['raised']}; border: 1px solid {p['border']}; border-radius: 8px; padding: 9px 13px; }}
            QPushButton:hover {{ border-color: {p['accent']}; }}
            QPushButton:disabled {{ color: {p['muted']}; border-color: {p['border']}; background: {p['card']}; }}
            QPushButton[primary="true"] {{ background: {p['accent']}; color: {p['bg']}; border: none; font-weight: 700; }}
            QPushButton[primary="true"]:hover {{ background: {p['accent_hover']}; }}
            QPushButton[primary="true"]:disabled {{ background: {p['raised']}; color: {p['muted']}; }}
            QPushButton[nav="true"] {{ text-align: left; background: transparent; border: none; border-left: 3px solid transparent; border-radius: 6px; padding: 10px 12px; color: {p['muted']}; }}
            QPushButton[nav="true"]:hover {{ background: {p['card']}; color: {p['text']}; }}
            QPushButton[nav="true"]:checked {{ background: {p['raised']}; color: {p['text']}; font-weight: 700; border-left: 3px solid {p['accent']}; }}
            QLineEdit, QComboBox, QPlainTextEdit, QSpinBox {{ background: {p['panel']}; border: 1px solid {p['border']}; border-radius: 8px; padding: 8px; }}
            QLineEdit:focus, QComboBox:focus, QPlainTextEdit:focus, QSpinBox:focus {{ border-color: {p['accent']}; }}
            QLineEdit:disabled {{ color: {p['muted']}; }}
            QComboBox QAbstractItemView {{
                background: {p['panel']};
                color: {p['text']};
                selection-background-color: {p['raised']};
                selection-color: {p['text']};
                border: 1px solid {p['border']};
                outline: 0;
            }}
            QComboBox QAbstractItemView::item {{
                background: {p['panel']};
                color: {p['text']};
                padding: 6px 8px;
            }}
            QWidget#ComboPopup {{
                background: {p['panel']};
                border: 1px solid {p['border']};
            }}
            QTableWidget {{ background: {p['panel']}; alternate-background-color: {p['card']}; color: {p['text']}; gridline-color: {p['border']}; border: 1px solid {p['border']}; border-radius: 8px; selection-background-color: {p['raised']}; selection-color: {p['text']}; }}
            QTableWidget::item {{ background: {p['panel']}; color: {p['text']}; padding: 7px; border: none; }}
            QTableWidget::item:alternate {{ background: {p['card']}; }}
            QTableWidget::item:selected {{ background: {p['raised']}; color: {p['text']}; }}
            QHeaderView::section {{ background: {p['raised']}; color: {p['text']}; border: none; border-right: 1px solid {p['border']}; border-bottom: 1px solid {p['border']}; padding: 9px; font-weight: 700; }}
            QTableCornerButton::section {{ background: {p['raised']}; border: none; }}
            QProgressBar {{ background: {p['panel']}; border: none; border-radius: 4px; max-height: 8px; }}
            QProgressBar::chunk {{ background: {p['accent']}; border-radius: 4px; }}
            QScrollArea {{ border: none; background: transparent; }}
            QScrollArea > QWidget > QWidget {{ background: transparent; }}
            QScrollBar:vertical {{
                background: transparent;
                width: 9px;
                margin: 3px 2px 3px 2px;
                border: none;
            }}
            QScrollBar::handle:vertical {{
                background: {p['border']};
                min-height: 32px;
                border-radius: 4px;
                margin: 0 1px;
            }}
            QScrollBar::handle:vertical:hover {{
                background: {p['accent']};
            }}
            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {{
                height: 0;
                border: none;
                background: transparent;
            }}
            QScrollBar::add-page:vertical,
            QScrollBar::sub-page:vertical {{
                background: transparent;
            }}
            QScrollBar:horizontal {{
                background: transparent;
                height: 9px;
                margin: 2px 3px 2px 3px;
                border: none;
            }}
            QScrollBar::handle:horizontal {{
                background: {p['border']};
                min-width: 32px;
                border-radius: 4px;
                margin: 1px 0;
            }}
            QScrollBar::handle:horizontal:hover {{
                background: {p['accent']};
            }}
            QScrollBar::add-line:horizontal,
            QScrollBar::sub-line:horizontal {{
                width: 0;
                border: none;
                background: transparent;
            }}
            QScrollBar::add-page:horizontal,
            QScrollBar::sub-page:horizontal {{
                background: transparent;
            }}
            QWidget#InfoRail {{ background: {p['panel']}; }}
            QSplitter::handle {{ background: transparent; }}
            QSplitter::handle:hover {{ background: {p['border']}; }}
            QTreeWidget[role="rail"] {{ background: transparent; border: none; }}
            QTreeWidget[role="rail"]::item {{ border: none; padding: 0; background: transparent; }}
            QToolButton[crumb="true"] {{ background: transparent; border: none; padding: 3px 6px; font-weight: 600; color: {p['muted']}; }}
            QToolButton[crumb="true"]:hover {{ color: {p['text']}; }}
            QToolButton[railToggle="true"] {{ background: {p['card']}; border: 1px solid {p['border']}; border-radius: 6px; color: {p['muted']}; font-weight: 700; padding: 0; }}
            QToolButton[railToggle="true"]:hover {{ background: {p['raised']}; border-color: {p['accent']}; color: {p['text']}; }}
            QPushButton[strip="true"] {{ background: transparent; border: none; border-radius: 6px; color: {p['muted']}; font-weight: 700; padding: 0; }}
            QPushButton[strip="true"]:hover {{ background: {p['card']}; color: {p['text']}; }}
            QPushButton[strip="true"]:checked {{ background: {p['raised']}; color: {p['accent']}; }}
            QPushButton[link="true"] {{ background: transparent; border: none; text-align: left; padding: 9px 4px; font-size: 14px; font-weight: 600; color: {p['text']}; }}
            QPushButton[link="true"]:hover {{ color: {p['accent']}; }}
            QFrame[role="hairline"] {{ background: {p['border']}; border: none; }}
            QLabel[role="eyebrow"] {{ font-size: 10px; font-weight: 800; color: {p['muted']}; }}
            QLabel[role="subtitle"] {{ font-size: 22px; font-weight: 800; }}
            QLabel[role="entry"] {{ font-size: 19px; font-weight: 700; }}
            QLabel[role="body"] {{ font-size: 14px; }}
            QLabel[role="term"] {{ font-size: 14px; font-weight: 700; }}
            QLabel[role="stepNo"] {{ font-size: 11px; font-weight: 700; color: {p['muted']}; }}
            QLabel[role="crumbLeaf"] {{ color: {p['text']}; font-weight: 600; }}
            QProgressBar#ReadingProgress {{ background: transparent; border: none; border-radius: 0; max-height: 3px; }}
            QProgressBar#ReadingProgress::chunk {{ background: {p['accent']}; border-radius: 0; }}
            QToolTip {{ background: {p['panel']}; color: {p['text']}; border: 1px solid {p['border']}; padding: 5px; }}
            QLabel[state="info"] {{ color: {p['gold']}; font-weight: 700; }}
            QLabel#EquationChip {{ background: {p['panel']}; border: 1px solid {p['border']}; border-radius: 9px; padding: 10px 16px; color: {p['accent']}; font-family: 'JetBrains Mono', 'SFMono-Regular', Consolas, monospace; font-size: 21px; font-weight: 700; }}
            QFrame#MathWorkspace {{ background: {p['panel']}; border: 1px solid {p['border']}; border-radius: 12px; }}
            QFrame[mathHelper="true"] {{ background: {p['card']}; border: 1px solid {p['border']}; border-radius: 12px; }}
            QFrame#MathSep {{ background: {p['gridline']}; border: none; }}
            QLabel[mathRole="place"] {{ color: {p['muted']}; font-family: 'JetBrains Mono', 'SFMono-Regular', Consolas, monospace; font-size: 11px; font-weight: 600; }}
            QLabel[mathRole="rowLabel"] {{ color: {p['muted']}; font-weight: 700; font-size: 11px; padding-right: 8px; }}
            QLabel[mathRole="rowLabel"][operator="true"] {{ color: {p['text']}; font-family: 'JetBrains Mono', 'SFMono-Regular', Consolas, monospace; font-size: 15px; }}
            QLabel[mathRole="rowLabel"][accent="true"] {{ color: {p['accent']}; }}
            QLabel[mathRole="rowLabel"][small="true"] {{ font-size: 11px; padding-right: 6px; }}
            QLabel[mathRole="convText"] {{ font-family: 'JetBrains Mono', 'SFMono-Regular', Consolas, monospace; font-size: 17px; font-weight: 700; }}
            QLabel[mathRole="convRest"] {{ color: {p['muted']}; font-size: 12px; font-weight: 700; }}
            QLabel[mathRole="convEyebrow"] {{ color: {p['muted']}; font-size: 10px; font-weight: 800; }}
            QLabel[mathCell] {{ border-radius: 8px; font-family: 'JetBrains Mono', 'SFMono-Regular', Consolas, monospace; font-size: 17px; font-weight: 700; }}
            QLabel[mathCell][wideCell="true"] {{ font-size: 16px; }}
            QLabel[mathCell][smallCell="true"] {{ border-radius: 6px; font-size: 14px; }}
            QLabel[mathCell="given"] {{ background: {p['raised']}; border: 1px solid {p['border']}; color: {p['text']}; }}
            QLabel[mathCell="auto"] {{ background: {p['raised']}; border: 1px dashed {p['border']}; color: {p['muted']}; }}
            QLabel[mathCell="locked"] {{ background: {p['panel']}; border: 1px solid {p['border']}; color: {p['muted']}; }}
            QLabel[mathCell="mirror"] {{ background: {p['panel']}; border: 1px solid {p['gold']}; color: {p['gold']}; }}
            QLabel[mathCell="mirror"][empty="true"] {{ color: {p['muted']}; }}
            QLabel[mathCell="copy"] {{ background: {p['panel']}; border: 1px dashed {p['border']}; color: {p['muted']}; }}
            QLineEdit[mathCell="input"] {{ background: {p['bg']}; border: 1px dashed {p['accent']}; border-radius: 8px; color: {p['text']}; padding: 0; font-family: 'JetBrains Mono', 'SFMono-Regular', Consolas, monospace; font-size: 17px; font-weight: 700; selection-background-color: {p['accent']}; selection-color: {p['bg']}; }}
            QLineEdit[mathCell="input"][wideCell="true"] {{ font-size: 16px; }}
            QLineEdit[mathCell="input"][smallCell="true"] {{ border-radius: 6px; font-size: 14px; }}
            QLineEdit[mathCell="input"]:hover {{ border-color: {p['accent']}; background: {p['panel']}; }}
            QLineEdit[mathCell="input"]:focus {{ border: 1px solid {p['accent']}; background: {p['panel']}; }}
            QLineEdit[mathCell="input"][sync="true"] {{ border-color: {p['gold']}; }}
            QLineEdit[mathCell="input"][mark="ok"] {{ border: 1px solid {p['good']}; color: {p['good']}; background: {p['panel']}; }}
            QLineEdit[mathCell="input"][mark="bad"] {{ border: 1px solid {p['bad']}; color: {p['bad']}; background: {p['panel']}; }}
            QLineEdit[mathCell="input"]:disabled {{ background: {p['bg']}; color: {p['muted']}; }}
        """
