# RBAC Management System

## Project Overview
The RBAC (Role-Based Access Control) Management System is a web application developed using Python and Django. It manages users, roles, and permissions to control access to system resources.

## Technologies Used
- Python
- Django
- MySQL
- HTML
- CSS
- JavaScript

## Features
- Dashboard with statistics
- User Management (Add, View, Edit, Delete)
- Role Management
- Permission Management
- Role-Permission Assignment
- User-Role Assignment
- Search and Filter Users
- Dynamic Menu Generation
- Access Control

## User Roles
- Admin
- Manager
- User
- Guest
- Tester
- Developer

## Project Structure
- accounts/
- core/
- rbac_system/
- useraccounts/
- manage.py
- requirements.txt
- README.md

## Installation and Setup

1. Clone or download the project.
2. Create a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Configure database settings in the `.env` file.
5. Run migrations:

```bash
python manage.py migrate
```

6. Start the development server:

```bash
python manage.py runserver
```

7. Open http://127.0.0.1:8000/ in your browser.

## Testing

Run the following command:

```bash
python manage.py test
```

## Project Status
Development and testing are in progress.
# RBAC Management System

## Project Overview
The RBAC (Role-Based Access Control) Management System is a web-based application developed using Python, Django, and MySQL. It manages users, roles, and permissions to provide controlled access to system resources.

## Technologies Used
- Python
- Django
- MySQL
- HTML
- CSS
- JavaScript

## Features
- Dashboard with statistics
- User Management (Add, View, Edit, Delete)
- Role Management
- Permission Management
- Role-Permission Assignment
- User-Role Assignment
- Search and Filter
- Dynamic Menu Generation
- Role-Based Access Control
- Audit Logs
- Audit Reports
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
- accounts/
- core/
- rbac_system/
- useraccounts/
- manage.py
- requirements.txt
- README.md

## Installation and Setup

1. Download or clone the project.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Configure MySQL database settings in the `.env` file.
5. Run database migrations:

```bash
python manage.py migrate
```

6. Create an admin account if required:

```bash
python manage.py createsuperuser
```

7. Start the development server:

```bash
python manage.py runserver
```

8. Open the application in your browser:

http://127.0.0.1:8000/

## Testing

- Django system check:

```bash
python manage.py check
```

- Automated tests:

```bash
python manage.py test
```

- Manual verification of application pages, CRUD operations, audit reports, and exports.

## Project Status

Project development and manual verification completed successfully.

## Database Backup

A MySQL database backup is available as `rbac_db_backup.sql`.
