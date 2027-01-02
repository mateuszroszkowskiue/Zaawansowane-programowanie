import os

from queue_lock import lock, unlock

QUEUE_FILE = "queue.csv"


def add_job():
    lock()

    job_id = 1
    if os.path.exists(QUEUE_FILE):
        with open(QUEUE_FILE, "r") as file:
            job_id = len(file.readlines()) + 1

    with open(QUEUE_FILE, "a") as file:
        file.write(f"{job_id},pending\n")

    unlock()
    print(f"Dodano pracę nr {job_id}")


add_job()
