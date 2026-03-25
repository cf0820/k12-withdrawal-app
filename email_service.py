import os
import smtplib
from email.message import EmailMessage
from docx2pdf import convert
from dotenv import load_dotenv

load_dotenv()

SCHOOL_EMAILS = {
    '100': os.getenv('SCHOOL_EMAIL_100'),
    '300': os.getenv('SCHOOL_EMAIL_300'),
    '302': os.getenv('SCHOOL_EMAIL_302'),
    '301': os.getenv('SCHOOL_EMAIL_301'),
}


def _convert_to_pdf(docx_path):
    pdf_path = docx_path.replace('.docx', '.pdf')
    convert(docx_path, pdf_path)
    return pdf_path


def _build_message(sender, recipient, subject, body, pdf_data, pdf_filename):
    msg = EmailMessage()
    msg['From'] = sender
    msg['To'] = recipient
    msg['Subject'] = subject
    msg.set_content(body)
    msg.add_attachment(pdf_data, maintype='application', subtype='pdf', filename=pdf_filename)
    return msg


def send_withdrawal_emails(schoolcode, stu_name, exit_date, docx_path, parent_email=None):
    gmail_user = os.getenv('GMAIL_USER')
    gmail_password = os.getenv('GMAIL_APP_PASSWORD')
    enrollment_email = os.getenv('ENROLLMENT_EMAIL')
    school_email = SCHOOL_EMAILS.get(schoolcode)

    pdf_path = _convert_to_pdf(docx_path)

    with open(pdf_path, 'rb') as f:
        pdf_data = f.read()
    pdf_filename = os.path.basename(pdf_path)

    subject = f'Withdrawal Form – {stu_name} – Exit Date: {exit_date}'
    body = (
        f'Please find attached the completed withdrawal form for {stu_name} '
        f'with an exit date of {exit_date}.\n\n'
        f'This is an automated message from the Oro Grande School District '
        f'student withdrawal system.'
    )

    recipients = [r for r in [enrollment_email, school_email] if r]
    if parent_email:
        recipients.append(parent_email)

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(gmail_user, gmail_password)
        for recipient in recipients:
            msg = _build_message(gmail_user, recipient, subject, body, pdf_data, pdf_filename)
            smtp.send_message(msg)

    os.remove(docx_path)
    os.remove(pdf_path)
