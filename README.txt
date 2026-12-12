GOVTTRACK - Government Exam & Job Tracker
===========================================

REQUIREMENTS
- Python 3.10 or newer
- VS Code

RUN ON WINDOWS
1. Extract the GovtTrack folder.
2. Open the extracted GovtTrack folder in VS Code.
3. Open Terminal > New Terminal.
4. Run these commands one by one:

   py -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   py manage.py migrate
   py manage.py createsuperuser
   py manage.py runserver

5. Open this address in your browser:
   http://127.0.0.1:8000/

ADMIN PANEL
http://127.0.0.1:8000/admin/

Use the superuser username and password you created to log in.
Add, edit and delete exam notifications from the admin panel.

IMPORTANT
- This starter project uses SQLite, so you do not need to install MySQL.
- The included exam records are DEMO data only. Verify dates and details
  from the official recruiting body's website before applying.
- Add verified exams through the Django admin panel.
