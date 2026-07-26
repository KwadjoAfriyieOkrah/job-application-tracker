from init_db import get_db_connection


def get_or_create_company(cursor, name, website=None):
    cursor.execute('SELECT id FROM companies WHERE name = ?', (name,))
    existing = cursor.fetchone()

    if existing:
        return existing['id']

    cursor.execute('INSERT INTO companies (name, website) VALUES (?, ?)',
                    (name, website))
    return cursor.lastrowid


conn = get_db_connection()
cursor = conn.cursor()

# Wipe existing rows in child-to-parent order (interviews first, companies last)
# so we never violate a FOREIGN KEY constraint while deleting.
cursor.execute('DELETE FROM interviews')
cursor.execute('DELETE FROM applications')
cursor.execute('DELETE FROM jobs')
cursor.execute('DELETE FROM companies')

# Reset AUTOINCREMENT counters back to 0, so fresh ids start at 1 again.
cursor.execute("DELETE FROM sqlite_sequence")

# Insert one clean, deliberate chain: Google -> Software Engineer -> one application -> two interviews
company_id = get_or_create_company(cursor, 'Google', 'https://careers.google.com')

cursor.execute('''
    INSERT INTO jobs (company_id, job_title, status)
    VALUES (?, ?, ?)
''', (company_id, 'Software Engineer', 'open'))
job_id = cursor.lastrowid

cursor.execute('''
    INSERT INTO applications (job_id, date_applied, status, notes)
    VALUES (?, ?, ?, ?)
''', (job_id, '2026-07-01', 'applied', 'notes'))
application_id = cursor.lastrowid

cursor.execute('''
    INSERT INTO interviews (application_id, interview_datetime, interview_type, location, notes)
    VALUES (?, ?, ?, ?, ?)
''', (application_id, '2026-07-05 17:00', 'phone', 'remote', 'notes'))

cursor.execute('''
    INSERT INTO interviews (application_id, interview_datetime, interview_type, location, notes)
    VALUES (?, ?, ?, ?, ?)
''', (application_id, '2026-07-10 07:00', 'technical', 'onsite', 'notes'))

conn.commit()
conn.close()
print("Database reset and reseeded with one clean scenario!")