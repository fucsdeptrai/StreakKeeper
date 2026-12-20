import logging
import sys

from PySide6.QtCore import QThread

REPOSITORY = "https://github.com/fucsdeptrai/StreakKeeper"
logger = logging.getLogger(__name__)


def update_manager():
    if not getattr(sys, "frozen", False) or sys.platform not in ("darwin", "win32"):
        return None

    from velopack import GithubSource, UpdateManager

    try:
        return UpdateManager(GithubSource(REPOSITORY, prerelease=True))
    except RuntimeError:
        # PyInstaller builds outside a Velopack installation cannot update.
        return None


class UpdateDownload(QThread):
    def __init__(self, manager, parent):
        super().__init__(parent)
        self.manager = manager
        self.update = None
        self.failed = False

    def run(self):
        try:
            update = self.manager.check_for_updates()
            if update is not None:
                self.manager.download_updates(update)
                self.update = update
        except (RuntimeError, OSError):
            logger.exception("Unable to download StreakKeeper update")
            self.failed = True
