import threading
import time
import webbrowser

import requests
from uvicorn import Config, Server

from app.main import app, register_shutdown


def open_browser():
    while True:
        try:
            requests.get("http://127.0.0.1:8000")
            break
        except Exception:
            time.sleep(0.2)
    webbrowser.open("http://127.0.0.1:8000")


if __name__ == "__main__":
    threading.Thread(target=open_browser, daemon=True).start()

    config = Config(
        app,
        host="127.0.0.1",
        port=8000,
        log_config=None,
        access_log=False,
    )

    server = Server(config)
    register_shutdown(lambda: setattr(server, "should_exit", True))
    server.run()