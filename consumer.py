import os
import time

from queue_lock import lock, unlock

QUEUE_FILE = "queue.csv"
JOB_TIME = 30
CHECK_TIME = 5


def read_jobs():
    jobs = []
    if os.path.exists(QUEUE_FILE):
        with open(QUEUE_FILE, "r") as file:
            for line in file:
                job_id, status = line.strip().split(",")
                jobs.append([job_id, status])
    return jobs


def save_jobs(jobs):
    with open(QUEUE_FILE, "w") as file:
        for job in jobs:
            file.write(f"{job[0]},{job[1]}\n")


def take_job():
    lock()
    taken_id = None
    jobs = read_jobs()
    for job in jobs:
        if job[1] == "pending":
            job[1] = "in_progress"
            taken_id = job[0]
            save_jobs(jobs)
            break
    unlock()
    return taken_id


def finish_job(job_id):
    lock()
    jobs = read_jobs()
    for job in jobs:
        if job[0] == job_id:
            job[1] = "done"
    save_jobs(jobs)
    unlock()


while True:
    job_id = take_job()
    if job_id is None:
        print("Brak pracy, czekam...")
        time.sleep(CHECK_TIME)
    else:
        print(f"Rozpoczynam pracę nr {job_id}")
        time.sleep(JOB_TIME)
        finish_job(job_id)
        print(f"Zakończono pracę nr {job_id}")
