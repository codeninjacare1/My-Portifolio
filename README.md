# my_portfolio (Django)

Portfolio project with an admin-managed content model (Profile, Projects, Skills, Experience, Testimonials) and a contact form.

## Setup

1. Create/activate a virtual environment (example):
   - `py -m venv .venv`
2. Install dependencies:
   - `.venv\\Scripts\\python -m pip install -r requirements.txt`
3. Apply migrations:
   - `.venv\\Scripts\\python manage.py migrate`
4. Create an admin user:
   - `.venv\\Scripts\\python manage.py createsuperuser`

## Run the server

- `.venv\\Scripts\\python manage.py runserver`

Then open: `http://127.0.0.1:8000`

Admin:
- `http://127.0.0.1:8000/admin/`

## Configure contact email

By default, the contact form uses Django's console email backend (messages will appear in the terminal).

To send real emails, set these environment variables before running:
- `CONTACT_TO_EMAIL` (required recipient)
- `DJANGO_EMAIL_BACKEND` (e.g. `django.core.mail.backends.smtp.EmailBackend`)
- `DJANGO_EMAIL_HOST`, `DJANGO_EMAIL_PORT`, `DJANGO_EMAIL_HOST_USER`, `DJANGO_EMAIL_HOST_PASSWORD`, `DJANGO_EMAIL_USE_TLS`

## Add your content

1. Add one `Profile` in the admin (it is displayed across the site).
2. Add `Projects` (status `Published` to show them publicly).
3. Add `Skills` and `Experience`.
4. Optional: add `Testimonials`.
5. Use the public pages to preview your portfolio.

