# Project Setup Instructions

This guide will walk you through the process of setting up the **Great Minds** project on your local machine for development and testing purposes.

## Prerequisites

Before you begin, make sure you have the following installed on your system:

- **Python 3.10+** – Check with `python --version`
- **PostgreSQL** – Check with `psql --version`
- **Git** – Check with `git --version`
- **Redis** – Required for running Celery background tasks

Additionally, the project integrates the following external services:

- **Cloudinary** – For cloud-based media storage.
- **Mailjet** – For sending emails through SMTP.

These services require their own credentials to enable their respective functionality.

---

## Setup Guide

### Step 1: Clone the Repository

First, clone the project from GitHub and navigate into the project directory:

```bash
git clone https://github.com/IvanovTech24/Great-Minds.git
cd Great-Minds
```

### Step 2: Create and Activate a Virtual Environment

It is recommended to use a virtual environment to isolate the project's dependencies.

**On Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

> **Note:** If you encounter a PowerShell execution policy error, run the following command first:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the virtual environment again.

**On macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies

Once the virtual environment is activated, install all required Python packages:

```bash
pip install -r requirements.txt
```

### Step 4: Set Up the PostgreSQL Database

Make sure PostgreSQL is running.

Connect to PostgreSQL using an account with sufficient privileges (for example, the default `postgres` superuser):

```bash
psql -U postgres
```

Execute the following SQL commands to create the project database and its dedicated user:

```sql
CREATE USER great_minds_user WITH PASSWORD 'your_secure_password';

CREATE DATABASE great_minds_db OWNER great_minds_user;

ALTER ROLE great_minds_user SET client_encoding TO 'utf8';
ALTER ROLE great_minds_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE great_minds_user SET timezone TO 'UTC';
```

> **Important:** Replace `your_secure_password` with a strong password of your choice. You will need the same password when configuring your `.env` file.

To exit the PostgreSQL shell, run:

```sql
\q
```

### Step 5: Configure Environment Variables

The project uses environment variables to manage application settings and external service credentials.

In the root directory of the project, create a file named `.env`.

Use the provided `.env.example` file as a template. Copy its contents into `.env` and replace the placeholder values with your actual configuration.

#### 5.1. Django Configuration

```env
# APP info
SECRET_KEY=your-django-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
```

- `SECRET_KEY`: A secret key used by Django for cryptographic signing. It is required for the application to start.
- `DEBUG`: Set to `True` during local development.
- `ALLOWED_HOSTS`: A comma-separated list of hostnames allowed to access the application.

#### 5.2. PostgreSQL Configuration

```env
# DB credential
DB_NAME=great_minds_db
DB_USER=great_minds_user
DB_PASS=your_secure_password
DB_HOST=127.0.0.1
DB_PORT=5432
```

Make sure these values match the database and user created in Step 4.

#### 5.3. Email Configuration (Mailjet)

```env
# Email configuration (Mailjet)
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.mailjet.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-mailjet-api-key
EMAIL_HOST_PASSWORD=your-mailjet-secret-key
DEFAULT_FROM_EMAIL=your-verified-email@example.com
```

The project uses Mailjet SMTP for sending emails.

If the email configuration is omitted, Django uses its console email backend by default. In this mode, outgoing emails are displayed in the terminal instead of being sent.

To send real emails, configure your Mailjet API credentials and a verified sender address.

#### 5.4. Celery Configuration (Redis)

```env
# Celery configuration
REDIS_URL=redis://localhost:6379/0
```

The project uses Redis as the Celery message broker and result backend.

If `REDIS_URL` is not provided, the application defaults to a local Redis instance running on port `6379`.

Make sure Redis is running before starting Celery workers and scheduled tasks.

For production, use the Redis connection URL provided by your hosting provider.

#### 5.5. Cloudinary Configuration

```env
# Cloudinary configuration
CLOUDINARY_CLOUD_NAME=your-cloud-name
CLOUDINARY_API_KEY=your-api-key
CLOUDINARY_API_SECRET=your-api-secret
```

The project uses Cloudinary as its default media storage backend.

Configure your Cloudinary credentials to enable uploading and storing:

- Historical portraits.
- User profile avatars.
- Artwork and invention images.

A valid Cloudinary configuration is required for media upload functionality.

#### 5.6. Security Notes

- Never commit your `.env` file to version control.
- Keep API keys, passwords, and secret keys private.
- Use separate credentials for development and production environments.
- Make sure your `.env` file is listed in `.gitignore`.
- Do not use `DEBUG=True` in production.

### Step 6: Apply Database Migrations

Once the database and environment variables are configured, run the following command to create the required database tables:

```bash
python manage.py migrate
```

### Step 7: Create a Superuser (Admin)

To access the Django Admin panel and manage application data, create an administrator account:

```bash
python manage.py createsuperuser
```

Follow the prompts to enter your username, email address, and password.

### Step 8: Run the Development Server

Start the Django development server:

```bash
python manage.py runserver
```

The application should now be accessible locally:

- **Main Website:** [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- **Admin Panel:** [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

## Running Background Tasks

Great Minds uses **Celery** and **Redis** to execute asynchronous and scheduled tasks.

The project includes the following background tasks:

- **Quote of the Day:** A scheduled task that sends a daily quote.
- **Daily Stats Report:** A scheduled task that generates and sends application statistics to administrators.

The tasks are scheduled using Celery Beat.

### Step 1: Start Redis

Make sure your Redis server is running and accessible through the connection URL configured in `.env`.

For a local Redis installation, the default connection URL is:

```text
redis://localhost:6379/0
```

### Step 2: Start the Celery Worker

Open a separate terminal, activate the virtual environment, navigate to the project directory, and run:

```bash
celery -A great_minds worker -l info
```

The Celery worker is responsible for executing background tasks.

### Step 3: Start Celery Beat

Open another terminal, activate the virtual environment, navigate to the project directory, and run:

```bash
celery -A great_minds beat -l info
```

Celery Beat is responsible for scheduling periodic tasks according to the configuration in `settings.py`.

> **Note:** The Django development server, Redis, Celery Worker, and Celery Beat are separate processes. Keep them running in separate terminals when you want to test the complete background task functionality.

---

## Troubleshooting

### Database Connection Error

Double-check your `.env` file and make sure the following variables match your PostgreSQL configuration:

- `DB_NAME`
- `DB_USER`
- `DB_PASS`
- `DB_HOST`
- `DB_PORT`

Also, make sure the PostgreSQL service is running.

### Module Not Found (e.g., psycopg2)

Make sure your virtual environment is activated and install the dependencies again:

```bash
pip install -r requirements.txt
```

### Redis Connection Error

Make sure the Redis server is running and that the `REDIS_URL` variable points to the correct Redis instance.

If you are using the default local configuration, Redis should be accessible at:

```text
redis://localhost:6379/0
```

### Celery Worker Cannot Connect to Redis

Check the Redis connection URL and make sure Redis is running before starting the Celery worker.

Also, verify that the `REDIS_URL` environment variable is correctly configured.

### Cloudinary Configuration Error

Check that the following environment variables contain valid credentials:

- `CLOUDINARY_CLOUD_NAME`
- `CLOUDINARY_API_KEY`
- `CLOUDINARY_API_SECRET`

### Email Delivery Issues

If emails are not being sent, verify your Mailjet SMTP credentials:

- `EMAIL_HOST_USER`
- `EMAIL_HOST_PASSWORD`
- `DEFAULT_FROM_EMAIL`

Make sure your sender email address is verified in Mailjet.

### Port 8000 Already in Use

If port 8000 is already occupied, you can start the development server on another port:

```bash
python manage.py runserver 8080
```

You can then access the application at [http://127.0.0.1:8080/](http://127.0.0.1:8080/).