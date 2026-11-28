X10THINK CareerVault - Setup

1. Open this folder in VS Code.

2. Install the required package:
   pip install -r requirements.txt

3. Open database.py and check these values match your MySQL setup:
   DB_HOST = "localhost"
   DB_USER = "root"
   DB_PASSWORD = "root"
   DB_NAME = "career_vault"
   DB_PORT = 3306

   Change DB_PASSWORD if your MySQL root password is different.

4. Make sure your MySQL server is running.

5. Run the app:
   python main.py

The program will automatically create the career_vault database and all
tables the first time it runs (it uses career_vault.sql as the schema
reference, but main.py builds them itself through database.py so you don't
have to run the .sql file manually - though you can, if you prefer to set
it up in MySQL Workbench yourself).

Files:
main.py          - starts the app, holds all the frames
database.py       - mysql connection + creates tables
session.py        - keeps track of who is logged in
login.py / register.py
dashboard.py
profile.py / resume.py
education.py / skills.py / certificate.py / project.py
application.py / interview.py
report.py / search.py
career_vault.sql  - schema, same as what database.py creates

Login flow: Register -> Login -> Dashboard -> pick any section.
Each section saves to MySQL right away, dashboard counters update on login/refresh.
