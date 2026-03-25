import gspread
import os
from dotenv import load_dotenv

load_dotenv()


def log_withdrawal(schoolcode, stu_id, stu_name, stu_grade, exit_date, exit_reason,
                   timestamp, reason_for_leaving='', signature='', sig_date='', parent_copy='No'):
    gc = gspread.service_account(
        filename=os.getenv('GOOGLE_JSON')
    )

    sh = gc.open("Withdrawal Form Responses")
    sheet_map = {
        '100': sh.worksheet('OG Elementary'),
        '300': sh.worksheet('RP Elementary'),
        '302': sh.worksheet('RP Middle'),
        '301': sh.worksheet('RP High')
    }

    # SC to Sheet mapping
    sheet_map[schoolcode].append_row([stu_id, stu_name, stu_grade, exit_date, exit_reason,
                                      reason_for_leaving, timestamp, signature, sig_date, parent_copy])
