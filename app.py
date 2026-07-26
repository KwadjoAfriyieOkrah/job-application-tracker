from flask import Flask, render_template,request,redirect,url_for
from init_db import get_db_connection
from db_helpers import get_or_create_company, get_or_create_job

app = Flask(__name__)



@app.route("/")
def home():
    return render_template("home.html")

@app.route('/applications/new', methods=['GET', 'POST'])
def new_application():
    if request.method == 'POST':
        conn = get_db_connection()
        cursor = conn.cursor()

        company_name = request.form['company_name']
        website = request.form['website']
        job_title = request.form['job_title']
        date_applied = request.form['date_applied']

        company_id = get_or_create_company(cursor, company_name, website)
        job_id = get_or_create_job(cursor, company_id, job_title)

        cursor.execute('''
            INSERT INTO applications (job_id, date_applied, status, notes)
            VALUES (?, ?, ?, ?)
        ''', (job_id, date_applied, 'applied', ''))

        conn.commit()
        conn.close()

        return redirect(url_for('index'))

    return render_template('new_application.html')

@app.route('/applications')
def  index():
    conn = get_db_connection()
    cursor = conn.cursor()

    rows = cursor.execute('''
        SELECT
            applications.id,
            companies.name,
            jobs.job_title,
            applications.date_applied,
            applications.status,
            interviews.interview_datetime,
            interviews.interview_type
        FROM applications
        JOIN jobs on applications.job_id = jobs.id
        JOIN companies ON jobs.company_id = companies.id
        LEFT JOIN interviews ON interviews.application_id = applications.id
    ''')
    rows = cursor.fetchall()
    conn.close()
    return render_template('applications.html', applications=rows)

@app.route('/applications/<int:application_id>/edit', methods=['GET', 'POST'])
def edit_status(application_id):
    conn = get_db_connection()
    cursor =  conn.cursor()

    if request.method == 'POST':
        new_status = request.form['status']
        cursor.execute('UPDATE applications SET status = ? WHERE id = ?', (new_status,application_id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    else:
        cursor.execute('SELECT * FROM applications WHERE id = ?', (application_id,))
        application = cursor.fetchone() 
        conn.close()
        return render_template('edit_application.html', application=application)



@app.route('/applications/<int:application_id>/interviews', methods=['GET','POST'])
def interview_schedule(application_id):
    if request.method == 'POST':
        conn = get_db_connection()
        cursor = conn.cursor()

        location = request.form['location']
        interview_type= request.form['interview_type']
        interview_datetime= request.form['interview_datetime']
        notes = request.form.get('notes', '')

        cursor.execute('''
            INSERT INTO interviews (application_id,location,interview_type,interview_datetime,notes)
            VALUES (?,?,?,?,?)
            ''', (application_id, location, interview_type, interview_datetime, notes))
        
        conn.commit()
        conn.close()

        return redirect(url_for ('index'))

    application = cursor.execute('''
        SELECT applications.id, jobs.job_title, companies.name
        FROM applications
        JOIN jobs ON applications.job_id = jobs.id
        JOIN companies ON jobs.company_id = compaines.id
        WHERE application.id = ? 
    ''', (application_id,)).fetchone()

    conn.close()


    return render_template('interview_schedule.html', application=application)


#Delete function
@app.route('/applications/<int:application_id>/delete', methods=['POST'])
def delete_application(application_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(' DELETE FROM interviews WHERE application_id = ? ', (application_id,))
    cursor.execute('DELETE FROM applications WHERE id =?', (application_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)