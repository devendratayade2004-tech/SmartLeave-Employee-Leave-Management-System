# SmartLeave – Employee Leave & Workforce Management System

SmartLeave is a full-stack workforce management platform designed to streamline leave applications and approvals. Built with Django and PostgreSQL, it features role-based authentication, real-time notifications, and a responsive dashboard.

## Features
- **Role-Based Authentication**: Separate dashboards for Employees and Managers.
- **Leave Workflow**: Employees can apply for leave; Managers can approve or reject requests.
- **Notifications**: Automated alerts for status updates.
- **Dashboard Analytics**: Visual overview of leave statistics.
- **Responsive UI**: Built with Bootstrap 5 for a seamless experience across devices.

## Tech Stack
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **Backend**: Python, Django
- **Database**: PostgreSQL

## Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd SmartLeave
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Database Configuration**:
   - Create a PostgreSQL database named `smartleave_db`.
   - Update `smartleave/settings.py` with your database credentials.

5. **Run Migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a Superuser (Manager)**:
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the Development Server**:
   ```bash
   python manage.py runserver
   ```

## Folder Structure
```
SmartLeave/
├── manage.py
├── smartleave/          # Project configuration
├── leave_app/           # Core application logic
├── templates/           # HTML templates
├── static/              # CSS and JS files
├── requirements.txt
└── README.md
```

## License
MIT License
