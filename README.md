# Student Withdrawal Form Application

An internal web application developed for use in a K-12 school district to streamline the student withdrawal process. 
Previously handled manually, this tool allows office staff to look up a student by ID, collect withdrawal information, log the submission to Google Sheets for verification, and generate a completed withdrawal form as a PDF for printing.
This was developed to help capture reasons why students were withdrawing and to create an analytics dashboard to explore these reasons to help with retainment efforts.

## Features

- Student ID validation and lookup via district student information system API
- Displays student name, date of birth, and grade level for confirmation
- Withdrawal form with a restricted date picker, exit reason selection, and conditional fields
- Logs all submissions to a Google Sheet organized by school for staff verification
- Generates a completed withdrawal form as a PDF using a Word document template
- Deployed as an internal only tool accessible on the district network as withdrawals are always processed in the respective site's office

## Tech Stack

- **Python** / **Flask** — web framework
- **Waitress** — production WSGI server
- **IIS** — reverse proxy and SSL termination
- **NSSM** — runs the app as a Windows service
- **gspread** / **google-auth** — Google Sheets integration
- **docxtpl** — Word document mail merge
- **Microsoft Word** — headless DOCX to PDF conversion
- **requests** — API communication

## Project Structure
```
withdrawal_app/
├── app.py              # Flask application and route definitions
├── api.py              # Student API lookup logic
├── sheets.py           # Google Sheets logging logic
├── document.py         # Word document generation and PDF conversion
├── serve.py            # Waitress production server entry point
├── templates/
│   ├── index.html      # Student ID entry form
│   └── student.html    # Student info display and withdrawal form
├── static/
│   └── style.css       # Application styles
├── _Withdrawal_Form.docx  # Word document template with merge fields
└── merge_outputs/      # Generated withdrawal form PDFs
```

## Local Setup

1. Clone the repository
2. Install dependencies:
```
   pip install -r requirements.txt
```
3. Create a `.env` file in the project root with the required environment variables (see below)
4. Place your Google service account credentials JSON file in the project root
5. Run the development server:
```
   python app.py
```

## Environment Variables

Create a `.env` file in the project root with the following variables:
```
API_BASE_URL=your_api_base_url
API_KEY=your_api_key
GOOGLE_CREDENTIALS=your_credentials_filename.json
```

## Deployment

The application is deployed on a Windows Server with the following setup:

- **Waitress** serves the Flask application on `localhost:8080`
- **IIS** acts as a reverse proxy, handling incoming requests and SSL termination, forwarding traffic to Waitress
- **NSSM** runs the Waitress server as a Windows service, ensuring the application starts automatically on server reboot
- **Microsoft Word** is installed on the server for headless DOCX to PDF conversion

## Notes

- This application is intended for internal network use only and is not exposed externally
- Student data handled by this application is subject to FERPA guidelines
- Google Sheets logging serves as a human verification step before any data reaches the production database
