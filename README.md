# MOTORA EGYPT

MOTORA EGYPT is a premium car marketplace platform for Egypt, built with Flask, SQLite local development fallback, and production-ready structure for Google Cloud Run.

## Features

- Premium RTL Arabic landing page with luxury automotive aesthetic
- Public vehicle browsing, filtering, and search
- Dedicated vehicle detail pages with gallery and metadata
- Local favorites and recently viewed tracking in the browser
- Admin dashboard with secure login, listing management, uploads, and lead tracking
- SQLite development mode with local image storage fallback
- Production-ready structure for Cloud Run, Firestore, and Cloud Storage
- Health-check, SEO metadata, sitemap, robots, and custom error pages

## Local setup

1. Open PowerShell in the project folder.
2. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

4. Copy environment settings:

```powershell
Copy-Item .env.example .env
```

5. Update `.env` with your secure values before running in production.

6. Start the app:

```powershell
python app.py
```

The site will be available at http://127.0.0.1:5000.

## First admin setup

Use the command below to create the first admin account. Replace the values with a strong password.

```powershell
$env:ADMIN_USERNAME="admin"
$env:ADMIN_PASSWORD="StrongPassword123!"
python -c "from app.services.site import ensure_initial_admin; ensure_initial_admin()"
```

Then visit `/admin/login` and sign in.

## Run tests

```powershell
pytest -q
```

## Production deployment notes

This project is prepared for Google Cloud Run. Cloud services are optional and only used when configured. By default, the app runs locally with SQLite and filesystem uploads.

Set storage mode to `cloud` and configure the credentials and bucket variables before deployment.

## Important security note

Never ship a production password in source control. Always set `ADMIN_PASSWORD`, `SECRET_KEY`, and `WEBSITE_URL` using environment variables or Secret Manager.
