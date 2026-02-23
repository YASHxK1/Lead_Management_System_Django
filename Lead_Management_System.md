# 🧳 Lead Management System (Travel Agent CRM)

A beginner-friendly Django CRUD application for managing travel leads. Built with **function-based views**, **Django ORM**, and **SQLite** — ideal for learning Django fundamentals and preparing for backend developer interviews.

---

## 🚀 Setup & Run

### Prerequisites

- **Python 3.10+** installed on your system
- **pip** (comes with Python)
- **Git** (optional, for cloning)

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/DJ_CRUD.git
cd DJ_CRUD
```

### 2. Create a Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply Database Migrations

```bash
python manage.py makemigrations leads
python manage.py migrate
```

### 5. Create a Superuser (for Admin Panel)

```bash
python manage.py createsuperuser
```

> **Default Credentials (for quick testing):**
>
> | Field | Value |
> |-------|-------|
> | Username | `admin` |
> | Password | `admin123` |
>
> ⚠️ *Change these credentials in a production environment.*

### 6. Run the Development Server

```bash
python manage.py runserver
```

The app will be live at **http://127.0.0.1:8000/**

| URL                                      | Description            |
| ---------------------------------------- | ---------------------- |
| `http://127.0.0.1:8000/`                 | Redirects to Lead List |
| `http://127.0.0.1:8000/leads/`           | Lead List (all leads)  |
| `http://127.0.0.1:8000/leads/dashboard/` | Dashboard with stats   |
| `http://127.0.0.1:8000/admin/`           | Django Admin Panel     |
| `http://127.0.0.1:8000/accounts/login/`  | Login Page             |

---

## 📖 Project Overview

This is a **Lead Management System** designed for travel agencies. Travel agents can track potential customers (leads) who are interested in travel packages. The system supports the full **CRUD** lifecycle:

- **C**reate — Add new leads with customer details
- **R**ead — View all leads in a list or see individual lead details
- **U**pdate — Edit existing lead information
- **D**elete — Remove leads with a confirmation step

---

## 🛠️ Tech Stack

| Technology       | Purpose                            |
| ---------------- | ---------------------------------- |
| **Django 4.2**   | Web framework                      |
| **SQLite**       | Database (zero-config, file-based) |
| **Bootstrap 5**  | Frontend styling (via CDN)         |
| **HTML/CSS**     | Templates & custom styles          |
| **Python 3.10+** | Programming language               |

---

## 📁 Project Structure

```
DJ_CRUD/
├── requirements.txt
├── manage.py
├── leadcrm/                  # Django project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── leads/                    # Main app
│   ├── __init__.py
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── admin.py
│   └── apps.py
├── templates/
│   ├── base.html
│   ├── registration/
│   │   └── login.html
│   └── leads/
│       ├── lead_list.html
│       ├── lead_detail.html
│       ├── lead_form.html
│       ├── lead_delete.html
│       └── dashboard.html
└── static/
    └── css/
        └── style.css
```

---

## 📊 Database Model

### `Lead` Model

| Field            | Type                 | Description                 |
| ---------------- | -------------------- | --------------------------- |
| `name`           | `CharField(200)`     | Customer's full name        |
| `destination`    | `CharField(200)`     | Travel destination          |
| `budget`         | `DecimalField(10,2)` | Customer's budget in INR    |
| `travel_date`    | `DateField`          | Planned travel date         |
| `status`         | `CharField(20)`      | Lead status (choices below) |
| `assigned_agent` | `ForeignKey(User)`   | Agent handling the lead     |
| `created_at`     | `DateTimeField`      | Auto-set on creation        |
| `updated_at`     | `DateTimeField`      | Auto-updated on save        |

**Status Choices:** `New` → `Contacted` → `Quoted` → `Booked` / `Lost`

---

## ✨ Features

- **Dashboard** — Overview of lead counts by status and 5 most recent leads
- **Lead List with Filters** — Filter leads by status and travel date
- **CRUD Operations** — Create, Read, Update, Delete leads with form validation
- **Authentication** — Login-protected views using Django's built-in auth system
- **Admin Panel** — Full lead management via Django Admin with search & filters
- **Flash Messages** — Success notifications on create, update, and delete actions
- **Responsive UI** — Bootstrap 5 based templates that work on all screen sizes

---

## 🔗 URL Endpoints

| Method     | URL                   | View          | Description                   |
| ---------- | --------------------- | ------------- | ----------------------------- |
| `GET`      | `/leads/`             | `lead_list`   | List all leads (with filters) |
| `GET`      | `/leads/dashboard/`   | `dashboard`   | Dashboard with stats          |
| `GET`      | `/leads/<id>/`        | `lead_detail` | View single lead              |
| `GET/POST` | `/leads/create/`      | `lead_create` | Create a new lead             |
| `GET/POST` | `/leads/<id>/update/` | `lead_update` | Update existing lead          |
| `GET/POST` | `/leads/<id>/delete/` | `lead_delete` | Delete a lead                 |
| `GET/POST` | `/accounts/login/`    | Built-in      | Login page                    |
| `GET`      | `/admin/`             | Built-in      | Django Admin                  |

---

## 🧠 Key Concepts Demonstrated

This project is built to showcase fundamental Django and backend concepts:

- **Function-Based Views (FBVs)** — Simple, readable view functions
- **Django ORM** — QuerySets, filtering, counting, ordering
- **ModelForms** — Auto-generated forms from models with custom widgets
- **URL Routing** — Named URLs with dynamic parameters (`<int:pk>`)
- **Template Inheritance** — Base template extended by child templates
- **Authentication & Authorization** — `@login_required` decorator
- **CSRF Protection** — Built-in Django security via `{% csrf_token %}`
- **Flash Messages** — User feedback using Django's messages framework
- **Admin Customization** — `list_display`, `list_filter`, `search_fields`
- **ForeignKey Relationships** — Linking leads to users (agents)

---

## 📜 License

This project is open source and available for learning purposes.
