import os
import time

LOCK_FILE = "queue.lock"


def lock():
    while True:
        try:
            file = open(LOCK_FILE, "x")
            file.close()
            return
        except (FileExistsError, PermissionError):
            time.sleep(0.1)


def unlock():
    os.remove(LOCK_FILE)
