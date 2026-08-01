pkgname=python-browser-git
pkgver=0.r5.g342ea85
pkgrel=1
pkgdesc="QtWebEngine browser with profiles, tabs, bookmarks, and persistent sessions"
arch=('any')
url="https://github.com/EvansOgala/python-browser"
license=('MIT')
depends=(
  'python'
  'pyside6'
  'qt6-webengine'
)
makedepends=('git')
source=("$pkgname::git+https://github.com/EvansOgala/python-browser.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$pkgname"
  printf "0.r%s.g%s" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short HEAD)"
}

package() {
  cd "$srcdir/$pkgname"

  install -d "$pkgdir/usr/lib/python-browser"
  install -Dm644 main.py "$pkgdir/usr/lib/python-browser/main.py"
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
  install -Dm644 org.evans.PythonBrowser.metainfo.xml \
    "$pkgdir/usr/share/metainfo/org.evans.PythonBrowser.metainfo.xml"
  install -Dm644 org.evans.PythonBrowser.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/org.evans.PythonBrowser.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
