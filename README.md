# Lecture Hall Booking System

A web-based application for reserving lecture halls, managing
booking requests and organizing academic schedules.

## Technology Stack

- Backend: Python Django
- REST API: Django REST Framework
- Authentication: JWT
- Frontend: React, Vite, Axios and React Router
- Database: MySQL
- Version Control: Git and GitHub
- Docker: Optional for MySQL

## Prerequisites

- Git
- Python 3.14
- Node.js 24
- MySQL 8.4 or Docker Desktop

## Project Structure

```text
lecture-hall-booking-system/
├── .github/
├── backend/
│   ├── accounts/
│   ├── resources/
│   │   └── management/
│   │       └── commands/
│   │           └── seed_data.py
│   ├── bookings/
│   ├── scheduling/
│   ├── notifications/
│   ├── dashboard/
│   ├── config/
│   ├── manage.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── context/
│   │   ├── features/
│   │   ├── layouts/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── styles/
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── .env.example
│   └── package.json
├── .env.example
├── .gitignore
├── compose.yaml
└── README.md
```

## Installation

The following commands are intended for Windows Command Prompt.

### 1. Clone the Repository

```cmd
git clone -b develop https://github.com/rubanthanu/lecture-hall-booking-system.git
cd lecture-hall-booking-system
```

### 2. Create a Python Virtual Environment

```cmd
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install Backend Dependencies

```cmd
pip install -r backend\requirements.txt
```

### 4. Configure Environment Variables

From the project root:

```cmd
copy .env.example .env
```

Generate your own Django secret key:

```cmd
python -c "import secrets; print(secrets.token_hex(32))"
```

Update your local `.env` file with your database credentials
and generated Django secret key.

Never commit the `.env` file or share personal credentials.

### 5. Configure MySQL

Choose only ONE of the following methods.

#### Option A — Local MySQL

Create a database named `lhb_db` using MySQL Workbench
or the MySQL command line.

Configure a database user with permission to access and
modify this database.

Update your `.env` file:

```dotenv
DB_NAME=lhb_db
DB_USER=lhb_user
DB_PASSWORD=your_local_mysql_password
DB_HOST=127.0.0.1
DB_PORT=3306
```

Replace the example username and password with your actual
local MySQL credentials.

The `MYSQL_ROOT_PASSWORD` environment variable is only
required for the Docker setup.

#### Option B — Docker MySQL

Docker Desktop must be installed and running.

Configure your `.env` file:

```dotenv
DB_NAME=lhb_db
DB_USER=lhb_user
DB_PASSWORD=your_chosen_database_password
DB_HOST=127.0.0.1
DB_PORT=3307
MYSQL_ROOT_PASSWORD=your_chosen_root_password
```

Choose your own passwords before starting the container.

From the project root:

```cmd
docker compose up -d
```

Verify the container is running:

```cmd
docker ps
```

Docker is optional. Members using local MySQL do not need
to install or run Docker.

Both methods use the same Django models and migrations.

### 6. Run Database Migrations

```cmd
cd backend
python manage.py migrate
```

Django automatically creates the required database tables
using the committed migration files.

Do not manually create application tables in MySQL.

### 7. Load Shared Sample Data

Run:

```cmd
python manage.py seed_data
```

When prompted, enter and confirm your own local test password.

Password characters will not be visible while typing.

The seed command creates a common development dataset
for all six group members.

#### Sample Dataset

| Data               | Number of Records |
| ------------------ | ----------------: |
| Departments        |                 4 |
| Lecture halls      |                 6 |
| Users              |                 7 |
| Booking requests   |                12 |
| Timetables         |                 4 |
| Maintenance blocks |                 2 |
| Booking history    |                27 |
| Notifications      |                10 |
| Total              |                72 |

#### Sample User Accounts

| Username          | Role                   |
| ----------------- | ---------------------- |
| demo_admin        | Administrator          |
| demo_lecturer01   | Lecturer               |
| demo_lecturer02   | Lecturer               |
| demo_lecturer03   | Lecturer               |
| demo_studentrep01 | Student Representative |
| demo_studentrep02 | Student Representative |
| demo_studentrep03 | Student Representative |

Use the local test password entered during the seed process
to log in with any newly created sample account.

#### Seed Data Notes

- Sample data is intended for development and testing only.
- Sample records can be identified by their DEMO prefix.
- Booking dates are relative to the initial seed date.
- Running the command again does not duplicate unchanged records.
- Existing records and passwords are preserved.
- Sample data works with both local MySQL and Docker MySQL.
- The seed command requires Django development mode.
- No shared password or database backup is required.
- demo_admin is an application administrator, not a Django superuser.

### 8. Create a Django Superuser (Optional)

If you need access to the Django administration panel:

```cmd
python manage.py createsuperuser
```

Each member should create their own local superuser account.

The Django administration panel is primarily intended
for development and database management.

### 9. Start Django

```cmd
python manage.py runserver
```

Backend: http://127.0.0.1:8000

Django Admin: http://127.0.0.1:8000/admin/

Keep the backend terminal running.

### 10. Configure and Start React

Open a separate terminal in the project root.

```cmd
cd frontend
copy .env.example .env
npm ci
npm run dev
```

The frontend environment file should contain:

```dotenv
VITE_API_BASE_URL=http://127.0.0.1:8000/api/v1/
```

Frontend: http://localhost:5173

MySQL, Django and React must be running simultaneously.

Use one of the sample user accounts to test authentication
and role-based access.

## User Roles

### Administrator

- Manage users
- Manage lecture halls and departments
- Manage booking requests
- Create confirmed bookings
- Approve or reject booking requests
- Manage timetables and maintenance

### Lecturer

- Search available lecture halls
- Submit booking requests
- Manage permitted personal bookings
- View calendar
- View notifications
- Manage personal profile

### Student Representative

- Search available lecture halls
- Submit academic booking requests
- Manage permitted personal bookings
- View calendar
- View notifications
- Manage personal profile

## System Modules

| Module        | Responsibility                                |
| ------------- | --------------------------------------------- |
| Accounts      | Authentication, user management and profiles  |
| Resources     | Lecture halls and departments                 |
| Bookings      | Availability, booking creation and management |
| Scheduling    | Calendar, timetables and maintenance          |
| Notifications | Booking-related notifications                 |
| Dashboard     | Statistics and upcoming reservations          |

## API Base URL

http://127.0.0.1:8000/api/v1/

## Development Workflow

### Branch Structure

- `main`: Stable project version
- `develop`: Shared development branch
- `feature/*`: Individual feature development branches

### Feature Branches

| Feature                          | Branch                          |
| -------------------------------- | ------------------------------- |
| Authentication & User Management | feature/accounts                |
| Lecture Halls & Departments      | feature/resources               |
| Availability & Booking Creation  | feature/booking-creation        |
| Booking Management               | feature/booking-management      |
| Scheduling & Maintenance         | feature/scheduling              |
| Dashboard & Notifications        | feature/dashboard-notifications |

### Start Feature Development

Create your feature branch from the latest develop branch:

```cmd
git switch develop
git pull origin develop
git switch -c feature/your-feature-name
```

### Commit Changes

Commit regularly using your own GitHub account.

Review your changes before staging:

```cmd
git status
git add .
git commit -m "feat: describe your feature"
git push -u origin feature/your-feature-name
```

Create a pull request targeting the develop branch.

### Pull Request Rules

- Pull requests must be reviewed before merging.
- Fix identified issues before approval.
- Do not push directly to protected branches.
- Do not force push to shared branches.
- Keep feature branches updated with develop.
- Coordinate changes to shared models, routes and services.

## Update an Existing Local Project

When new changes are available in develop, first make sure
your working tree is clean.

```cmd
git switch develop
git pull origin develop
```

If backend dependencies have changed:

```cmd
pip install -r backend\requirements.txt
```

Update the local database and sample data:

```cmd
cd backend
python manage.py migrate
python manage.py seed_data
```

If frontend dependencies have changed:

```cmd
cd ..\frontend
npm ci
```

## Testing and Verification

### Backend Checks

From the backend directory:

```cmd
python manage.py check
python manage.py makemigrations --check --dry-run
```

### Frontend Build

From the frontend directory:

```cmd
npm run build
```

## Development Rules

- Follow the existing modular architecture.
- Use Django ORM for all database operations.
- Use REST API endpoints for frontend communication.
- Reuse shared React components and styles.
- Follow the approved prototype design.
- Enforce authorization and validation in the backend.
- Prevent conflicting lecture hall reservations.
- Coordinate shared booking conflict detection logic.
- Commit migration files when modifying models.
- Do not commit passwords, .env files or virtual environments.
- Do not commit node_modules or generated build files.
- Avoid modifying another member's module without discussion.
- Test your changes before creating a pull request.
- Maintain individual Git contributions throughout development.
- Keep GitHub issue checklists updated.

## Project Status

- [x] GitHub repository and branch structure
- [x] Django backend foundation
- [x] MySQL database configuration
- [x] Initial database models and migrations
- [x] JWT authentication
- [x] React frontend foundation
- [x] Protected routes
- [x] Shared layout and navigation
- [x] Administration sub-navigation
- [x] Modular feature page structure
- [x] Shared sample dataset
- [ ] Individual feature development
- [ ] Module integration
- [ ] Final testing
- [ ] Presentation and contribution documentation
- [ ] Final submission
