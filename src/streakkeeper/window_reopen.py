import hashlib
import os
import time
from pathlib import Path

from PySide6.QtNetwork import QLocalServer, QLocalSocket


def server_name(lock_path: Path) -> str:
    path = os.path.normcase(str(lock_path))
    digest = hashlib.sha256(os.fsencode(path)).hexdigest()[:32]
    return f"streakkeeper-window-{digest}"


def listen_for_reopen(lock_path: Path, window) -> QLocalServer:
    server = QLocalServer(window)
    server.setSocketOptions(QLocalServer.SocketOption.UserAccessOption)

    def reopen_window():
        while (client := server.nextPendingConnection()) is not None:
            window.show_window()
            client.disconnected.connect(client.deleteLater)
            client.write(b"1")
            client.disconnectFromServer()

    server.newConnection.connect(reopen_window)
    server.listen(server_name(lock_path))
    return server


def request_reopen(lock_path: Path) -> bool:
    name = server_name(lock_path)
    deadline = time.monotonic() + 2
    while time.monotonic() < deadline:
        client = QLocalSocket()
        client.connectToServer(name)
        if client.waitForConnected(200):
            if client.bytesAvailable() or client.waitForReadyRead(800):
                return bytes(client.read(1)) == b"1"
            return False
        time.sleep(0.05)
    return False
