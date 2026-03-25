from flask import Flask, render_template, request
from api import get_student
from sheets import log_withdrawal
from export import document_export
from email_service import send_withdrawal_emails
from datetime import datetime
import os

BASE_DIR = os.path.dirname(__file__)

min_date = '2025-06-04'
max_date = '2026-06-05'

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/student', methods=['POST'])
def form():
    today = datetime.today().strftime('%Y-%m-%d')
    schoolcode = request.form['schoolcode']
    stu_id = request.form['stu_id']
    if not stu_id.isdigit() or len(stu_id) != 9:
        return render_template('index.html', error=f"'{stu_id}' is not a valid ID. Please enter a 9-digit number.")
    student = get_student(schoolcode, stu_id)
    if student is None:
        return render_template('index.html', error=f"No student found for ID '{stu_id}'. Please verify the ID and try again.")

    stu_name = student['FirstName'] + ' ' + student['LastName']
    stu_dob = student['Birthdate']
    dt = datetime.fromisoformat(stu_dob)
    formatted_stu_dob = dt.strftime('%m/%d/%Y')
    stu_grade = student['Grade']

    return render_template('student.html',
                           stu_name=stu_name, formatted_stu_dob=formatted_stu_dob, stu_grade=stu_grade, stu_id=stu_id,
                           today=today, min_date=min_date, max_date=max_date, schoolcode=schoolcode)

EXIT_REASON_LABELS = {
    '160-TransCAPublic': 'Transferring to a public CA school',
    '180-TransCAPrivate': 'Transferring to a private CA school',
    '200-TransOutOfState': 'Moving out of state',
    '240-TransOutOfCountry': 'Moving out of the U.S.',
}

SCHOOL_NAMES = {
    '100': 'Oro Grande Elementary',
    '300': 'Riverside Preparatory E.S.',
    '302': 'Riverside Preparatory M.S.',
    '301': 'Riverside Preparatory H.S.',
}

@app.route('/submit', methods=['POST'])
def submit():
    today = datetime.today().strftime('%Y-%m-%d')
    schoolcode = request.form['schoolcode']
    stu_id = request.form['stu_id']
    stu_name = request.form['stu_name']
    stu_grade = request.form['stu_grade']
    exit_date = request.form['exit_date']
    exit_reason = request.form['exit_reason']
    stu_dob = request.form['stu_dob']
    reason_for_leaving = request.form.get('reason_for_leaving', '')

    return render_template('confirm.html',
                           schoolcode=schoolcode,
                           school_name=SCHOOL_NAMES.get(schoolcode, schoolcode),
                           stu_id=stu_id,
                           stu_name=stu_name,
                           stu_grade=stu_grade,
                           stu_dob=stu_dob,
                           exit_date=exit_date,
                           exit_reason=exit_reason,
                           exit_reason_label=EXIT_REASON_LABELS.get(exit_reason, exit_reason),
                           reason_for_leaving=reason_for_leaving,
                           today=today)

@app.route('/confirm', methods=['POST'])
def confirm():
    schoolcode = request.form['schoolcode']
    stu_id = request.form['stu_id']
    stu_name = request.form['stu_name']
    stu_grade = request.form['stu_grade']
    exit_date = request.form['exit_date']
    exit_reason = request.form['exit_reason']
    stu_dob = request.form['stu_dob']
    reason_for_leaving = request.form.get('reason_for_leaving', '')
    signature = request.form['signature']
    sig_date = request.form['sig_date']
    parent_copy = request.form.get('parent_copy', '')
    parent_email = request.form.get('parent_email', '') if parent_copy == 'yes' else ''
    timestamp = datetime.now().strftime('%m/%d/%Y %H:%M:%S')

    docx_path = document_export(stu_id, schoolcode, stu_name, stu_dob, stu_grade, exit_date, exit_reason,
                                signature, sig_date, reason_for_leaving)
    log_withdrawal(schoolcode, stu_id, stu_name, stu_grade, exit_date, exit_reason,
                   timestamp, reason_for_leaving, signature, sig_date,
                   'Yes' if parent_copy == 'yes' else 'No')
    send_withdrawal_emails(schoolcode, stu_name, exit_date, docx_path,
                           parent_email if parent_email else None)

    return render_template('success.html',
                           stu_name=stu_name,
                           school_name=SCHOOL_NAMES.get(schoolcode, schoolcode),
                           exit_date=exit_date,
                           signature=signature)

if __name__ == '__main__':
    app.run(debug=True)
