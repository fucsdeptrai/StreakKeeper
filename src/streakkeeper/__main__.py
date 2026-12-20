import sys


def run():
    if getattr(sys, "frozen", False) and sys.platform in ("darwin", "win32"):
        from velopack import App

        App().set_auto_apply_on_startup(False).run()

    from streakkeeper.app import main

    return main()


if __name__ == "__main__":
    raise SystemExit(run())
