pkgname=python-browser
pkgver=2.2.0
pkgrel=3
pkgdesc="QtWebEngine browser with profiles, tabs, bookmarks, and persistent sessions"
arch=('any')
url="https://github.com/EvansOgala/python-browser"
license=('MIT')
depends=(
  'python'
  'pyside6'
  'qt6-webengine'
)
conflicts=('python-browser-git')
optdepends=(
  'gtk4: GTK interface support'
  'libadwaita: native libadwaita interface'
  'python-gobject: GTK and libadwaita bindings'
  'webkitgtk-6.0: WebKit engine for the GTK browser interface'
)



package() {
  cd "$srcdir"

  install -d "$pkgdir/usr/lib/python-browser"
  install -Dm644 gtk_main.py "$pkgdir/usr/lib/python-browser/gtk_main.py"
  install -Dm644 ui.py "$pkgdir/usr/lib/python-browser/ui.py"
  install -Dm644 adw_style.py "$pkgdir/usr/lib/python-browser/adw_style.py"
  install -Dm644 gtk_style.py "$pkgdir/usr/lib/python-browser/gtk_style.py"
  install -Dm644 main.py "$pkgdir/usr/lib/python-browser/main.py"
  install -Dm644 qt_style.py "$pkgdir/usr/lib/python-browser/qt_style.py"
  install -Dm644 pyside_ui.py "$pkgdir/usr/lib/python-browser/pyside_ui.py"
  install -Dm644 storage.py "$pkgdir/usr/lib/python-browser/storage.py"
  install -Dm644 org.evans.PythonBrowser.svg "$pkgdir/usr/lib/python-browser/org.evans.PythonBrowser.svg"
  install -Dm644 windows/pyside_ui.py "$pkgdir/usr/lib/python-browser/windows/pyside_ui.py"
  install -Dm644 windows/org.evans.PythonBrowser.svg "$pkgdir/usr/lib/python-browser/windows/org.evans.PythonBrowser.svg"

  install -Dm755 /dev/stdin "$pkgdir/usr/bin/python-browser" <<'LAUNCHER'
#!/bin/sh
exec /usr/bin/python3 /usr/lib/python-browser/main.py "$@"
LAUNCHER

  install -Dm644 org.evans.PythonBrowser.desktop \
    "$pkgdir/usr/share/applications/org.evans.PythonBrowser.desktop"
  install -Dm644 org.evans.PythonBrowser.Gtk.desktop \
    "$pkgdir/usr/share/applications/org.evans.PythonBrowser.Gtk.desktop"
  install -Dm755 python-browser-gtk.sh "$pkgdir/usr/bin/python-browser-gtk"
  install -Dm644 org.evans.PythonBrowser.metainfo.xml \
    "$pkgdir/usr/share/metainfo/org.evans.PythonBrowser.metainfo.xml"
  install -Dm644 org.evans.PythonBrowser.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/org.evans.PythonBrowser.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
