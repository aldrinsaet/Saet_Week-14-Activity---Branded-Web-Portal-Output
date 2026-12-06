# Sampaguita Lounge - Branded Web Portal (Week 14)

NTC_PC15 Python Programming 2 w/ Lab - Django Templates (DTL)

A 4-page Django site (Home, About, Events, Contact). Every page extends one
shared `templates/base.html` using `{% extends %}` / `{% block content %}`,
and styling comes from `static/css/style.css` linked with `{% static %}`.

## Run it

    pip install -r requirements.txt
    python manage.py runserver

Open http://127.0.0.1:8000/

## Run the tests

    python manage.py test

## Where things are

| File | Purpose |
| --- | --- |
| `templates/base.html` | Shared header, navigation, footer, `{% block content %}` |
| `templates/home.html`, `about.html`, `events.html`, `contact.html` | Child pages (extend base.html) |
| `static/css/style.css` | The shared stylesheet |
| `config/settings.py` | `STATIC_URL`, `STATICFILES_DIRS`, template `DIRS`, app registered |
| `pages/views.py`, `pages/urls.py` | Views and routes |
| `pages/tests.py` | Tests that every page extends base.html and links the CSS |
