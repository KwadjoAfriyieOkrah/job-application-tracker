from init_db import get_db_connection
from db_helpers import get_or_create_company, get_or_create_job


conn = get_db_connection()
cursor = conn.cursor()

company_id = get_or_create_company(cursor, 'Google', 'https://careers.google.com')
job_id = get_or_create_job(cursor, company_id, 'software engineer')

cursor.execute('''
    INSERT INTO applications(job_id, date_applied,status,notes)
    VALUES (?,?,?,?)
''', (job_id, '2026-07-01','applied','notes'))

application_id = cursor.lastrowid

cursor.execute('''
    INSERT INTO interviews (application_id,interview_datetime,interview_type,location,notes)
    VALUES (?,?,?,?,?)
''', (application_id,'2026-07-10 07:00','onsite','Accra','notes'))




conn.commit()
conn.close()




