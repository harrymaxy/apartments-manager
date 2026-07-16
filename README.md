# 🏢 ApartmentsManager

A Django web application for managing rental properties — landlords, buildings, houses, tenants, rent pricing history, and payments.

Built with **Django 6.x** and **Django REST Framework**.

---

## What This App Does

- **Landlords** — Register property owners with their contact info
- **Buildings** — Track buildings owned by each landlord
- **Houses** — Manage individual rentable units within buildings
- **Tenants** — Store tenant biodata (name, ID, phone, email, emergency contacts)
- **Rent History** — Record how rent prices change over time for each house
- **Payments** — Track rent payments with support for cash, bank transfer, and mobile money

The app provides both a **web interface** (HTML pages with login) and a **REST API** (JSON endpoints for programmatic access).

---

## Prerequisites

Before you begin, make sure you have the following installed on your computer:

| Tool | How to check | How to install |
|------|-------------|----------------|
| **Python 3.11+** | `python --version` | Download from [python.org](https://www.python.org/downloads/) |
| **pip** (Python package manager) | `python -m pip --version` | Comes with Python. If missing: `python -m ensurepip` |
| **Git** | `git --version` | Download from [git-scm.com](https://git-scm.com/downloads) |

> 💡 **Windows users**: When installing Python, make sure to check ✅ "Add Python to PATH" during installation.

---

## Installation (Step by Step)

### 1. Clone the repository

Open a terminal (Command Prompt, PowerShell, or Terminal on Mac/Linux) and run:

```bash
git clone https://github.com/taytedd/apartments-manager.git
cd apartments-manager
```

### 2. Create a virtual environment (recommended)

A virtual environment keeps this project's packages separate from your system Python.

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

> After activation, you should see `(venv)` at the beginning of your terminal prompt.

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

This installs Django and Django REST Framework.

### 4. Set up the database

```bash
python manage.py migrate
```

This creates all the database tables. The app uses SQLite by default — no database server needed.

### 5. Create an admin user

```bash
python manage.py createsuperuser
```

You'll be prompted to enter:
- Username (e.g., `admin`)
- Email (can leave blank, just press Enter)
- Password (e.g., `admin123` — it will warn you it's too simple, type `y` to confirm)

**Remember these credentials — you'll need them to log in!**

### 6. (Optional) Load sample data

To populate the database with test landlords, buildings, tenants, and payments:

```bash
python manage.py seed_data
```

This creates:
- 3 landlords
- 4 buildings (in Nairobi, Kisumu, Mombasa, Nakuru)
- 18 houses
- 5 tenants with biodata
- 8 rent records showing price changes over time
- 13 payments using different payment methods

> You can run `seed_data` again anytime to reset the test data.

---

## Running the App

```bash
python manage.py runserver
```

The app starts at: **http://127.0.0.1:8000/**

> If port 8000 is already in use, specify a different port:
> ```bash
> python manage.py runserver 8001
> ```
> Then use http://127.0.0.1:8001/ instead.

---

## Using the App

### Web Interface (requires login)

| Page | URL | Description |
|------|-----|-------------|
| Login | http://127.0.0.1:8000/login/ | Sign in with your credentials |
| Dashboard | http://127.0.0.1:8000/ | Overview with stats and recent payments |
| Landlords | http://127.0.0.1:8000/landlords/ | View all landlords |
| Buildings | http://127.0.0.1:8000/buildings/ | View all buildings with houses |
| Tenants | http://127.0.0.1:8000/tenants/ | View tenant registry |
| Payments | http://127.0.0.1:8000/payments/ | View all payment records |
| Django Admin | http://127.0.0.1:8000/admin/ | Full admin panel to add/edit/delete data |

### REST API (no login required)

The API returns JSON and can be tested in a browser (shows a nice browsable interface) or with tools like curl/Postman.

| Endpoint | Description |
|----------|-------------|
| http://127.0.0.1:8000/api/ | API root — lists all available endpoints |
| http://127.0.0.1:8000/api/landlords/ | List/create landlords |
| http://127.0.0.1:8000/api/buildings/ | List/create buildings |
| http://127.0.0.1:8000/api/houses/ | List/create houses |
| http://127.0.0.1:8000/api/tenants/ | List/create tenants |
| http://127.0.0.1:8000/api/rent-records/ | List/create rent records |
| http://127.0.0.1:8000/api/payments/ | List/create payments |

#### Example: Create a landlord with curl

```bash
curl -X POST http://127.0.0.1:8000/api/landlords/ \
  -H "Content-Type: application/json" \
  -d '{"name": "John Doe", "phone": "0700123456", "email": "john@example.com"}'
```

#### Example: Create a payment

```bash
curl -X POST http://127.0.0.1:8000/api/payments/ \
  -H "Content-Type: application/json" \
  -d '{"tenant": 1, "house": 1, "amount": 15000, "payment_date": "2026-07-15", "payment_method": "mobile_money"}'
```

Supported payment methods: `cash`, `bank_transfer`, `mobile_money`

---

## Project Structure

```
apartments-manager/
├── manage.py                  # Django management script
├── requirements.txt           # Python dependencies
├── rent_management/           # Project configuration
│   ├── settings.py            # App settings (database, installed apps, etc.)
│   ├── urls.py                # Main URL routing
│   └── wsgi.py                # Web server interface
└── rentals/                   # Main application code
    ├── models.py              # Database models (Landlord, Building, House, etc.)
    ├── serializers.py         # API serializers (convert models to/from JSON)
    ├── views.py               # API viewsets (handle API requests)
    ├── template_views.py      # Web page views (handle HTML page requests)
    ├── urls.py                # API URL routes
    ├── template_urls.py       # Web page URL routes
    ├── admin.py               # Django admin configuration
    ├── templates/rentals/     # HTML templates for the web interface
    └── management/commands/   # Custom management commands (seed_data)
```

---

## Troubleshooting

### "python is not recognized"
Python isn't in your system PATH. Reinstall Python and check ✅ "Add Python to PATH".

### "No module named django"
You forgot to install dependencies. Run: `pip install -r requirements.txt`

### "That port is already in use"
Another app is using port 8000. Use a different port: `python manage.py runserver 8001`

### "Invalid username or password" on login
Make sure you created a superuser (step 5). You can create another one anytime with `python manage.py createsuperuser`.

### Want to start fresh?
Delete the database file and re-run migrations:
```bash
del db.sqlite3          # Windows
rm db.sqlite3           # Mac/Linux

python manage.py migrate
python manage.py createsuperuser
python manage.py seed_data
```

---
