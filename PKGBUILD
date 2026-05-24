pkgname=python-browser-git
pkgver=0.r5.g342ea85
pkgrel=1
pkgdesc="GTK4 system helper dashboard with quick actions and notes"
arch=('any')
url="https://github.com/EvansOgala/python-browser"
license=('MIT')
options=('!strip' '!debug')
depends=(
  'python'
  'python-gobject'
  'gtk4'
  'xdg-utils'
  'python-psutil'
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

build() {
  cd "$srcdir/$pkgname"
  python3 -m PyInstaller --clean --noconfirm --log-level=ERROR PythonBrowser.spec
}

package() {
  cd "$srcdir/$pkgname"

  install -d "$pkgdir/usr/lib/python-browser"
  cp -a dist/PythonBrowser/. "$pkgdir/usr/lib/python-browser/"

  install -Dm755 /dev/stdin "$pkgdir/usr/bin/python-browser" <<'LAUNCHER'
#!/bin/sh
exec /usr/lib/python-browser/PythonBrowser "$@"
LAUNCHER

  install -Dm644 org.evans.PythonBrowser.desktop \
    "$pkgdir/usr/share/applications/org.evans.PythonBrowser.desktop"
  install -Dm644 org.evans.PythonBrowser.metainfo.xml \
    "$pkgdir/usr/share/metainfo/org.evans.PythonBrowser.metainfo.xml"
  install -Dm644 org.evans.PythonBrowser.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/org.evans.PythonBrowser.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
