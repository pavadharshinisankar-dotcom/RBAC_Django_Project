# RBAC Management System

## Project Overview

The Role-Based Access Control (RBAC) Management System is a web-based application developed using Python and Django. It manages users, roles, and permissions to provide controlled access to system resources.

## Technologies Used

- Python
- Django
- MySQL
- HTML
- CSS
- JavaScript

## Key Features

- Dashboard with statistics
- User Management (Add, View, Edit, Delete)
- Role Management
- Permission Management
- Role-Permission Assignment
- User-Role Assignment
- Search and Filter
- Dynamic Menu Generation
- Role-Based Access Control
- Audit Logs and Audit Reports
- User Activity Analytics
- PDF and Excel Export
- Django Admin Panel

## User Roles

- Admin
- Manager
- User
- Guest
- Tester
- Developer

## Project Structure

```text
RBAC_Django_Project/
├── accounts/
├── core/
├── rbac_system/
├── useraccounts/
├── Screenshots/
├── Video/
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone Repository

```bash
git clone https://github.com/pavadharshinisankar-dotcom/RBAC_Django_Project.git
cd RBAC_Django_Project
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file and configure SECRET_KEY, DEBUG, and database settings.

Do not upload your `.env` file to GitHub.

### 6. Run Migrations

```bash
python manage.py migrate
```

### 7. Create Admin Account

```bash
python manage.py createsuperuser
```

### 8. Run Development Server

```bash
python manage.py runserver
```

Open in browser:

http://127.0.0.1:8000/

## Testing

Check Django configuration:

```bash
python manage.py check
```

Run automated tests:

```bash
python manage.py test
```

## Screenshots and Demo

Project screenshots are available in the `Screenshots/` folder.

Project demonstration video is available in the `Video/` folder.

## Project Status

Core development, feature implementation, and manual verification completed.

## Author

**pavadharshinisankar-dotcom**

GitHub: https://github.com/pavadharshinisankar-dotcom

## Repository

https://github.com/pavadharshinisankar-dotcom/RBAC_Django_Project
