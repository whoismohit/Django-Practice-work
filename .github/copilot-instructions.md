# Copilot Instructions for SampleProject (Django)

## Project Overview
This is a Django web application structured with a main project folder (`SampleProject`) and a single app (`Studyplanner`). The database is SQLite by default (`db.sqlite3`).

## Architecture & Key Files
- `manage.py`: Entry point for Django management commands.
- `SampleProject/`: Contains global project settings and URL routing.
  - `settings.py`: Main configuration (apps, middleware, database, etc.).
  - `urls.py`: Root URL dispatcher; includes app URLs.
- `Studyplanner/`: Django app for core features.
  - `models.py`: App data models.
  - `views.py`: App views (request handlers).
  - `urls.py`: App-specific URL patterns (must be included in project `urls.py`).
  - `admin.py`: Admin interface registration.
  - `tests.py`: App-level tests.
  - `migrations/`: Database migration files.

## Developer Workflows
- **Run server:**
  ```powershell
  python manage.py runserver
  ```
- **Make migrations:**
  ```powershell
  python manage.py makemigrations
  python manage.py migrate
  ```
- **Run tests:**
  ```powershell
  python manage.py test
  ```
- **Create app:**
  ```powershell
  python manage.py startapp <appname>
  ```

## Patterns & Conventions
- **App URLs:** Each app (e.g., `Studyplanner`) should define its own `urls.py` and be included in the project's root `urls.py` using `include()`.
- **Models:** Define models in `models.py` and run migrations to update the database.
- **Views:** Use function-based or class-based views in `views.py`. Route requests via app `urls.py`.
- **Admin:** Register models in `admin.py` for Django admin access.
- **Testing:** Place tests in `tests.py` within each app.

## Integration Points
- **Database:** Default is SQLite; configured in `settings.py`.
- **Admin:** Accessible via `/admin/` after registering models.
- **Static/Media Files:** Not configured by default; add settings as needed.

## Example: Including App URLs
In `SampleProject/urls.py`:
```python
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('studyplanner/', include('Studyplanner.urls')),
]
```

## Tips for AI Agents
- Always update migrations after changing models.
- Follow Django's naming and structural conventions for new apps and features.
- Reference `settings.py` for configuration changes.
- Use the built-in test runner for validation.

---
If any section is unclear or missing, please provide feedback for improvement.
