def main():
    try:
        from pyside_ui import PythonBrowserQtApp
    except Exception as exc:
        print(exc)
        raise SystemExit(1)

    PythonBrowserQtApp.run_app()


if __name__ == "__main__":
    main()
