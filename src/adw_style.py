from __future__ import annotations

import gi

gi.require_version("Adw", "1")
gi.require_version("Gtk", "4.0")
from gi.repository import Adw, Gtk


def apply_color_scheme(theme_name: str) -> None:
    """Use libadwaita's supported color-scheme API for dark/light appearance."""
    manager = Adw.StyleManager.get_default()
    scheme = {
        "light": Adw.ColorScheme.FORCE_LIGHT,
        "dark": Adw.ColorScheme.FORCE_DARK,
    }.get(theme_name, Adw.ColorScheme.DEFAULT)
    manager.set_color_scheme(scheme)


def install_adw_shell(
    window: Adw.ApplicationWindow, content: Gtk.Widget
) -> tuple[Adw.ToolbarView, Adw.HeaderBar]:
    """Give an existing GTK page a native libadwaita header and toolbar shell."""
    header = Adw.HeaderBar()
    title = Adw.WindowTitle(title=window.get_title() or "", subtitle="")
    header.set_title_widget(title)

    toolbar = Adw.ToolbarView()
    toolbar.add_top_bar(header)
    toolbar.set_content(content)
    window.set_content(toolbar)
    return toolbar, header


def add_status_bar(toolbar: Adw.ToolbarView, label: Gtk.Label) -> None:
    footer = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    footer.add_css_class("toolbar")
    footer.set_margin_start(18)
    footer.set_margin_end(18)
    footer.set_margin_top(7)
    footer.set_margin_bottom(9)
    label.set_xalign(0)
    label.add_css_class("dim-label")
    footer.append(label)
    toolbar.add_bottom_bar(footer)
