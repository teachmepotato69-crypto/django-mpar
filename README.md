# ELEC4 Module 7 – Django Student System

## 1. Set up the environment
```
python -m venv venv
venv\Scripts\activate            # Windows   (macOS/Linux: source venv/bin/activate)
python -m pip install -r requirements.txt
```

## 2. Create the PostgreSQL database (pgAdmin Query Tool or psql)
```sql
CREATE DATABASE student_db;
CREATE USER django_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE student_db TO django_user;
-- connect to student_db, then:
GRANT USAGE, CREATE ON SCHEMA public TO django_user;
```

## 3. (Optional) set the DB password as an environment variable
```
set DB_PASSWORD=your_password          # Windows CMD  (macOS/Linux: export DB_PASSWORD=...)
```
If not set, settings.py falls back to `your_password`.

## 4. Migrate and run
```
python manage.py check
python manage.py makemigrations students
python manage.py migrate
python manage.py showmigrations
python manage.py createsuperuser
python manage.py runserver
```

## 5. Open in the browser
- http://127.0.0.1:8000/students/            -> Home
- http://127.0.0.1:8000/students/about/      -> About
- http://127.0.0.1:8000/students/list/       -> Student list
- http://127.0.0.1:8000/students/student/1/  -> Student detail
- http://127.0.0.1:8000/admin/               -> Add students here

## 6. Optional: tests
```
python manage.py test
```
(Needs CREATE DATABASE permission: `ALTER USER django_user CREATEDB;`)

## Deploy on Render (PostgreSQL + Web Service)
Build Command:
```
pip install -r requirements.txt && python manage.py collectstatic --no-input && python manage.py migrate
```
Start Command:
```
gunicorn config.wsgi:application
```
Environment variables on the web service:
- `DATABASE_URL` = Internal Database URL of your Render PostgreSQL
- `DJANGO_SECRET_KEY` = any long random string
- `DEBUG` = False

Run migrations from your PC against the Render database (PowerShell, current terminal only):
```
$env:DATABASE_URL = "<External Database URL>"
python manage.py migrate
python manage.py seed_students
python manage.py createsuperuser
```
Never commit the database URL to GitHub.

## Teacher management
- Teacher dashboard and records: http://127.0.0.1:8000/students/teachers/
- Add teacher: http://127.0.0.1:8000/students/teachers/create/
- Seed sample teachers:
```powershell
python manage.py seed_teachers
```
