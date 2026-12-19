# Healthcare Backend

A Django REST Framework backend for managing patients, doctors, and patient-doctor mappings with JWT authentication and PostgreSQL.

## Setup

1. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   Copy `.env.example` to `.env` and fill in your `SECRET_KEY` and PostgreSQL credentials:
   ```env
   SECRET_KEY=your-secret-key-here
   DEBUG=True
   DB_NAME=healthcare_db
   DB_USER=postgres
   DB_PASSWORD=your-password-here
   DB_HOST=localhost
   DB_PORT=5432
   ```

4. **Run database migrations**
   Make sure the PostgreSQL database (`healthcare_db`) exists, then run:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Start the development server**
   ```bash
   python manage.py runserver
   ```
