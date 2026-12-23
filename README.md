# Lecture Hall Booking System

A web-based system for reserving lecture halls, managing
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
├── backend/
│   ├── accounts/
│   ├── resources/
│   ├── bookings/
│   ├── scheduling/
│   ├── notifications/
│   ├── dashboard/
│   ├── config/
│   ├── manage.py
│   └── requirements.txt
├── frontend/
│   └── src/
│       ├── components/
│       ├── context/
│       ├── features/
│       ├── layouts/
│       ├── routes/
│       ├── services/
│       └── styles/
├── .env.example
├── .gitignore
├── compose.yaml
└── README.md
```

## Installation

### 1. Clone the repository

```cmd
git clone -b develop https://github.com/rubanthanu/lecture-hall-booking-system.git
cd lecture-hall-booking-system
```

### 2. Create a Python virtual environment

```cmd
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install backend dependencies

```cmd
pip install -r backend\requirements.txt
```

### 4. Configure environment variables

```cmd
copy .env.example .env
```

Update the .env file with your own database configuration
and Django secret key. Never commit this file.

### 5. Configure MySQL

Option A - Local MySQL

Create a database named lhb_db using MySQL Workbench
or the MySQL command line.

Configure your own database username and password.

DB_HOST=127.0.0.1
DB_PORT=3306

Option B - Docker MySQL

Configure the environment variables required by compose.yaml.

```cmd
docker compose up -d
```

Use port 3307 if using the project's default Docker port mapping.

Docker is optional. Each member can use their own local
MySQL installation.

### 6. Run database migrations

```cmd
cd backend
python manage.py migrate
```

### 7. Create a local administrator

```cmd
python manage.py createsuperuser
```

Each member should create their own administrator account.

### 8. Start Django

```cmd
python manage.py runserver
```

Backend: http://127.0.0.1:8000

Django Admin: http://127.0.0.1:8000/admin/

### 9. Configure and start React

Open a separate terminal in the project root.

```cmd
cd frontend
copy .env.example .env
npm ci
npm run dev
```

Frontend: http://localhost:5173

## User Roles

- Administrator
- Lecturer
- Student Representative

## API Base URL

http://127.0.0.1:8000/api/v1/

## Development Workflow

- main: Stable project version
- develop: Shared development branch
- feature/*: Individual feature branches

Create a feature branch from the latest develop branch.

```cmd
git switch develop
git pull origin develop
git switch -c feature/your-feature-name
```

Commit your changes using your own GitHub account.

```cmd
git add .
git commit -m "feat: describe your feature"
git push -u origin feature/your-feature-name
```

Create a pull request to the develop branch.

## Development Rules

- Follow the existing modular architecture.
- Use Django ORM for all database operations.
- Use REST API endpoints for frontend communication.
- Reuse shared React components and styles.
- Enforce authorization and validation in the backend.
- Commit migration files when modifying models.
- Do not commit passwords, .env files or virtual environments.
- Do not commit node_modules.
- Avoid modifying another member's module without discussion.
- Test your changes before creating a pull request.

## Project Status

The shared backend and frontend foundation is established.
Individual feature development is in progress.