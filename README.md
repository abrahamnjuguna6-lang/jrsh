# jrsh

jrsh is a tuition management platform that lets parents discover, book, and manage vetted tutors for online and in-person lessons, while tutors manage students, lessons, assignments, resources, and progress reports.

## Tech Stack

- Python 3.13
- Django 6.0.6
- SQLite (development database)
- Tailwind CSS via the CDN script (no build step yet — see Notes)

## Project Structure

```
jrsh/
├── main/                              # Django project root
│   ├── manage.py
│   ├── requirements.txt
│   ├── accounts/                      # Authentication, user roles, and auth templates
│   │   └── templates/accounts/        # index/login/register page templates
│   ├── static/images/jrsh/            # Logo + lifestyle photography
│   ├── templates/                     # Shared site-wide templates
│   │   ├── base.html                  # Marketing layout: header/nav/footer
│   │   └── auth_base.html             # Minimal layout for login/register screens
│   └── main/                          # Django settings/urls/wsgi/asgi
├── DESIGN.md                          # jrsh brand/design system reference
└── README.md
```

## User Roles

- **Parent** — manages students, books tutors, tracks progress, handles payments
- **Tutor** — teaches, manages assignments/resources, reports progress
- **Student** — attends lessons, completes assignments, accesses resources (created by a Parent, not self-registered)
- **Administrator** — manages the platform, verifies tutors, manages users, resolves disputes

Authentication uses a custom email-based `User` model (`accounts` app) with a `role` field, plus per-role profile models (`ParentProfile`, `TutorProfile`, `StudentProfile`).

## Pages

- `/` — marketing landing page
- `/accounts/login/` — login
- `/accounts/register/parent/` — parent sign-up
- `/accounts/register/tutor/` — tutor sign-up
- `/accounts/students/create/` — a logged-in Parent adds a Student (role-gated)
- `/admin/` — Django admin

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

   The app will be available at `http://127.0.0.1:8000/`.

## Running Tests

```bash
cd main
python manage.py test accounts
```

## Notes

- Tailwind is loaded via the CDN `<script>` tag (no build step) — fine for this MVP stage, but should be swapped for a real Tailwind build (e.g. `django-tailwind`) before production, since the CDN script isn't purged/optimized.
- `db.sqlite3` and any virtual environment directories are gitignored — each developer runs their own local database and environment.
- Page designs are authored in Google Stitch first, then hand-adapted into Django templates — see `DESIGN.md` for the brand/design system reference.
