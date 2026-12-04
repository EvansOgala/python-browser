# Python Browser

QtWebEngine browser with tabs, profiles, bookmarks, history, downloads, and persistent sign-ins.

## Features

- Multiple persistent browser profiles
- Tabs with restore-on-launch sessions
- Bookmarks, history, downloads, and search shortcuts
- Chromium-based QtWebEngine rendering on Linux and Windows

## Dependencies

### Runtime

- Python 3.11+

Linux stack:

- PySide6 with QtWebEngine

Windows stack:

- PySide6 (Qt)
- Recommended: `smartctl` in `PATH` for SMART health/temperature data
- Optional: `psutil` for richer disk enumeration

Install `smartctl` on Windows:

```powershell
winget install smartmontools.smartmontools
```

Then run Disk Health Monitor from an elevated terminal (Run as Administrator) for best SMART access.

The Windows app can also prompt to relaunch itself as Administrator when SMART access is blocked.

### Install dependencies by distro

#### Arch Linux / Nyarch

```bash
sudo pacman -S --needed python pyside6 qt6-webengine
```

#### Debian / Ubuntu

```bash
sudo apt update
sudo apt install -y python3-pyside6.qtwebengine
```

#### Fedora

```bash
sudo dnf install -y python3-pyside6 qt6-qtwebengine
```

## Run from source

### Linux

```bash
cd /home/'your username'/Documents/python-browser
python3 main.py
```

For the optional native GNOME browser, install `python-gobject`, `gtk4`, `libadwaita`, and `webkitgtk-6.0`, then run `python3 gtk_main.py`. Packages add a “Python Browser (GNOME)” menu entry and the `python-browser-gtk` command. The Qt interface includes Midnight, Paper, Nord, Sunset, and Forest palettes.

### Windows

```powershell
cd C:\Users\your-username\Documents\python-browser
py -m pip install PySide6 PySide6-Addons
py main.py
```

## Build AppImage

### Build requirements

```bash
python3 -m pip install --user pyinstaller
```

Install `appimagetool` in `PATH`, or place one of these files in `./tools/`:

- `appimagetool.AppImage`
- `appimagetool-x86_64.AppImage`

### Build command

```bash
cd /home/'your username'/Documents/python-browser
chmod +x build-appimage.sh
./build-appimage.sh
```

The script outputs an `.AppImage` file in the project root.

## Build Windows (PyInstaller)

```powershell
cd C:\Users\your-username\Documents\disk-health-monitor
build-windows.bat
```

The executable is emitted into `dist\DiskHealthMonitor\`.
