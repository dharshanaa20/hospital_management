# CarePoint – Hospital ERP

A web-based Hospital Management System developed using Django and MySQL as part of the Data Alcott Systems Python Internship.

## Internship Details

- **Organization:** Data Alcott Systems
- **Task ID:** PY-HC-001
- **Student Code:** DAS-HC-001
- **Project Name:** CarePoint – Hospital ERP
- **Technology:** Python, Django, MySQL, HTML, CSS, Bootstrap 5, JavaScript

## Project Overview

CarePoint is a Hospital Management System designed to simplify hospital operations through a centralized web application. It helps manage patients, appointments, billing, medical records, pharmacy inventory, hospital staff, and wards.

## Key Features

### 1. Dashboard
- Hospital overview and summary information.
- Quick access to important modules.

### 2. Patient Management
- Register and manage patient information.
- View patient details.
- Search patient records.

### 3. Appointment Management
- Book and manage appointments.
- View appointment schedules.
- Update appointment status.
- Prevent doctor double-booking.

### 4. Billing and Payments
- Create patient invoices.
- Track payment status.
- Record individual payments.
- Generate PDF invoices.

### 5. Medical Records
- Maintain patient medical records.
- Store diagnoses and treatment information.
- Manage prescriptions.

### 6. Pharmacy Management
- Add and manage medicines.
- Track medicine stock.
- Highlight low-stock medicines.

### 7. Staff Management
- Manage hospital staff information.
- Organize staff by department and role.

### 8. Ward Management
- Manage hospital wards.
- Track ward capacity and available beds.

### 9. Reports
- View hospital reports.
- Export report data to Excel.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| MySQL 8 | Database |
| Django ORM | Database operations |
| HTML5 | Page structure |
| CSS3 | Styling |
| Bootstrap 5 | Responsive interface |
| JavaScript | Frontend interactions |
| ReportLab | PDF generation |
| OpenPyXL | Excel export |

## Database Models

The application contains 12 primary models:

1. Department
2. Patient
3. Staff
4. Ward
5. Appointment
6. Admission
7. Invoice
8. MedicalRecord
9. Medicine
10. Prescription
11. PrescriptionItem
12. Payment

## Installation and Setup

### Prerequisites

- Python 3.8 or later
- MySQL Server 8.0
- MySQL Workbench
- Visual Studio Code

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd hospital_management
```

### 2. Create a virtual environment

```bash
py -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root and configure:

```env
DJANGO_SECRET_KEY=your_secret_key
DB_NAME=hospital_db
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
```

Do not publish your `.env` file or database credentials.

### 6. Create the MySQL database

```sql
CREATE DATABASE hospital_db;
```

### 7. Apply migrations

```bash
py manage.py migrate
```

### 8. Create an administrator account

```bash
py manage.py createsuperuser
```

### 9. Start the development server

```bash
py manage.py runserver
```

Open the application at:

http://127.0.0.1:8000/

## Testing

Automated model tests were implemented using Django's testing framework.

Run tests:

```bash
py manage.py test patients
```

**Test Results:**
- Total tests: 17
- Passed: 17
- Failed: 0

Django system check:

```bash
py manage.py check
```

Result: No system-check issues identified.

## Project Structure

```text
hospital_management/
│
├── hospital/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── patients/
│   ├── migrations/
│   ├── templates/
│   ├── static/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
│
├── manage.py
├── requirements.txt
├── README.md
└── .env
```


## Project Demo

YouTube Demo: To be added.

## Github

Live Application URL: To be added.

## Internship Blog Submission

Blog Submission Portal:

https://www.freeinternships.in/blog/

## Future Enhancements

- Role-based access control.
- Advanced analytics and reporting.
- Online appointment notifications.
- Improved pharmacy management.
- Cloud deployment and scalability.

## Author

**Student Code:** DAS-HC-001

**Internship Organization:** Data Alcott Systems

**Project:** CarePoint – Hospital ERP

---

Developed as part of the Data Alcott Systems Python Internship.
