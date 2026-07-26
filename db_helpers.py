
def get_or_create_company(cursor,name,website=None):
    cursor.execute('SELECT id FROM companies WHERE name = ?', (name,))
    existing = cursor.fetchone()

    if existing:
        return existing['id']
    
    cursor.execute('INSERT INTO companies (name, website) VALUES(?,?)',
                    (name,website))
    return cursor.lastrowid

def get_or_create_job(cursor, company_id, job_title):
    cursor.execute('SELECT id FROM jobs WHERE company_id = ? AND job_title =?', (company_id, job_title))
    existing = cursor.fetchone()

    if existing:
        return existing['id']
    
    cursor.execute('INSERT INTO jobs (company_id, job_title) VALUES(?,?)',
                   (company_id,job_title))
    return cursor.lastrowid

