import time

from database import connect

JOB_TIME = 30
CHECK_TIME = 5


def take_job():
    connection = connect()
    connection.execute("BEGIN IMMEDIATE")
    cursor = connection.execute("SELECT id FROM jobs WHERE status = 'pending'")
    job = cursor.fetchone()
    taken_id = None
    if job is not None:
        taken_id = job[0]
        connection.execute(
            "UPDATE jobs SET status = 'in_progress' WHERE id = ?", (taken_id,)
        )
    connection.commit()
    connection.close()
    return taken_id


def finish_job(job_id):
    connection = connect()
    connection.execute(
        "UPDATE jobs SET status = 'done' WHERE id = ?", (job_id,)
    )
    connection.commit()
    connection.close()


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
        