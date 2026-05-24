from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk

APP_CSS = b"""
window,
.background {
  background-color: @window_bg_color;
}

button {
  border-radius: 999px;
  padding: 8px 14px;
  min-height: 36px;
}

button.suggested-action,
button.destructive-action {
  border-radius: 999px;
}

entry,
spinbutton,
dropdown,
combobox,
scrolledwindow,
textview,
list,
frame > border,
notebook > stack {
  border-radius: 14px;
}

frame > border {
  border: 1px solid alpha(@accent_bg_color, 0.16);
  background-color: alpha(@accent_bg_color, 0.03);
}

list row {
  border-radius: 12px;
  margin: 3px 4px;
  padding: 6px 10px;
}

list row:hover {
  background-color: alpha(@accent_bg_color, 0.09);
}

list row:selected {
  background-color: alpha(@accent_bg_color, 0.20);
}

.title-2 {
  letter-spacing: 0.02em;
}

.dim-label {
  opacity: 0.86;
}
"""


def install_material_smooth_css(window: Gtk.Window) -> Gtk.CssProvider:
  # Force dark theme variables for Python Browser (keep dark-only for now)
  provider = Gtk.CssProvider()
  css_text = APP_CSS.decode('utf-8')
  replacements = {
    '@window_bg_color': '#0f172a',
    '@accent_bg_color': '#2563eb',
  }
  for k, v in replacements.items():
    css_text = css_text.replace(k, v)
  provider.load_from_data(css_text.encode('utf-8'))

  # Ensure GTK prefers the dark theme so widgets use dark variants
  try:
    gtk_settings = Gtk.Settings.get_default()
    if gtk_settings is not None:
      gtk_settings.set_property('gtk-application-prefer-dark-theme', True)
  except Exception:
    pass

  display = window.get_display()
  Gtk.StyleContext.add_provider_for_display(
    display,
    provider,
    Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION,
  )
  return provider
