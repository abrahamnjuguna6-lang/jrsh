# Tutor Connect

Tutor Connect is a marketplace and learning-management platform that lets parents discover, book, and manage homeschool tutors, while tutors deliver lessons, assignments, resources, and progress reports. The platform supports both online and in-person learning.

## Tech Stack

- Python 3.13
- Django 6.0.6
- SQLite (development database)

## Project Structure

```
jrsh/
├── main/                   # Django project root
│   ├── manage.py
│   ├── requirements.txt
│   ├── accounts/           # Authentication & user roles app
│   └── main/                # Django settings/urls/wsgi/asgi
└── README.md
```

## User Roles

- **Parent** — manages students, books tutors, tracks progress, handles payments
- **Tutor** — teaches, manages assignments/resources, reports progress
- **Student** — attends lessons, completes assignments, accesses resources (created by a Parent, not self-registered)
- **Administrator** — manages the platform, verifies tutors, manages users, resolves disputes

Authentication uses a custom email-based `User` model (`accounts` app) with a `role` field, plus per-role profile models (`ParentProfile`, `TutorProfile`, `StudentProfile`).

## Setup

1. **Clone the repo**

   ```bash
   git clone git@github.com:abrahamnjuguna6-lang/jrsh.git
   cd jrsh
   ```

2. **Create and activate a virtual environment**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate    # Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r main/requirements.txt
   ```

4. **Apply database migrations**

   ```bash
   cd main
   python manage.py migrate
   ```

5. **Create an administrator account**

   ```bash
   python manage.py createsuperuser
   ```

   You'll be prompted for an email and password (the platform uses email as the login identifier, not a username).

6. **Run the development server**

   ```bash
   python manage.py runserver
   ```

   The app will be available at `http://127.0.0.1:8000/`. The Django admin is at `/admin/`.

## Running Tests

```bash
cd main
python manage.py test accounts
```

## Notes

- This is an early-stage MVP: authentication models, forms, and login/logout views exist, but frontend templates are not yet implemented.
- `db.sqlite3` and any virtual environment directories are gitignored — each developer runs their own local database and environment.
