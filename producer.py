from database import connect


def add_job():
    connection = connect()
    connection.execute("INSERT INTO jobs (status) VALUES ('pending')")
    connection.commit()
    connection.close()
    print("Dodano pracę")


add_job()
