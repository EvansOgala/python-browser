import argparse


def main():
    parser = argparse.ArgumentParser(description="Python Browser")
    parser.add_argument("--adwaita", action="store_true", help="Use the GTK/libadwaita interface")
    args = parser.parse_args()

    if args.adwaita:
        from ui import PythonBrowserApp

        PythonBrowserApp().run(None)
        return

    try:
        from pyside_ui import PythonBrowserQtApp
    except Exception as exc:
        print(exc)
        raise SystemExit(1)

    PythonBrowserQtApp.run_app()


if __name__ == "__main__":
    main()
