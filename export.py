from docxtpl import DocxTemplate
import os

BASE_DIR = os.path.dirname(__file__)

def document_export(stu_id, schoolcode, stu_name, stu_dob, stu_grade,
                    exit_date, exit_reason, signature, sig_date, reason_for_leaving=''):
    # create an object and load mail merge
    doc = DocxTemplate(os.path.join(BASE_DIR, '_Withdrawal_Form.docx'))

    # translate code back to name for merge
    if schoolcode == '100':
        schoolcode = 'Oro Grande Elementary'
    elif schoolcode == '300':
        schoolcode = 'Riverside Preparatory E.S.'
    elif schoolcode == '302':
        schoolcode = 'Riverside Preparatory M.S.'
    elif schoolcode == '301':
        schoolcode = 'Riverside Preparatory H.S.'

    # dictionary of merged fields
    contex = {
        'school_name': schoolcode,
        'stu_name': stu_name,
        'stu_dob': stu_dob,
        'stu_grade': stu_grade,
        'exit_date': exit_date,
        'exit_reason': exit_reason,
        'reason_for_leaving': reason_for_leaving,
        'signature': signature,
        'sig_date': sig_date
    }
    # render merge fields
    doc.render(contex)
    # create output directory if it does not exist
    os.makedirs(os.path.join(BASE_DIR, 'merge_outputs'), exist_ok=True)
    # save the output and return the path for downstream use
    output_path = os.path.join(BASE_DIR, 'merge_outputs', f'{stu_id}_withdrawal_form.docx')
    doc.save(output_path)
    return output_path
