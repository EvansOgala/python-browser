"""Native GNOME/libadwaita launcher for Python Browser."""
from __future__ import annotations

import sys

from ui import PythonBrowserApp


if __name__ == "__main__":
    sys.exit(PythonBrowserApp().run(sys.argv))
