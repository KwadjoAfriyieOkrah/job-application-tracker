import sqlite3


def get_db_connection():
    conn = sqlite3.connect('job_tracker.db')
    conn.execute( 'PRAGMA foreign_keys = ON;')
    conn.row_factory = sqlite3.Row
    return conn 


def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()



    #Create companies table.
    cursor.execute('''CREATE TABLE IF NOT EXISTS  companies(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        website TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')


    #Create table for jobs.
    cursor.execute('''CREATE TABLE IF NOT EXISTS jobs(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company_id INTEGER NOT NULL,
        job_title TEXT NOT NULL,
        status TEXT NOT NULL DEFAULT 'open',
        website TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ,
        FOREIGN KEY(company_id) REFERENCES companies(id)
    )''')

    #Create table applications.
    cursor.execute('''CREATE TABLE IF NOT EXISTS applications(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        job_id INTEGER NOT NULL,
        date_applied DATE NOT NULL,
        status TEXT NOT NULL DEFAULT 'applied',
        notes TEXT,
        FOREIGN KEY(job_id) REFERENCES jobs(id)
    )''')


    #create table interviews.
    cursor.execute('''CREATE TABLE IF NOT EXISTS  interviews(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        application_id INTEGER NOT NULL,
        interview_datetime TIMESTAMP NOT NULL,
        interview_type TEXT NOT NULL,
        location TEXT NOT NULL,
        notes TEXT,
        FOREIGN KEY(application_id) REFERENCES applications(id)
    )''')

    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
    print("Database initialized successfully!")

    