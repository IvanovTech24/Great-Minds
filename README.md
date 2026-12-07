# Great Minds

## Project Overview

**Great Minds** is a comprehensive, interactive web-based encyclopedia dedicated to history's greatest minds.

The application brings together biographies, masterpieces, inventions, quotes, and historical influences between notable figures from the worlds of art, music, and science, including Leonardo da Vinci, Johann Sebastian Bach, Nikola Tesla, Thomas Edison, and Henry Ford.

The platform is designed to manage complex relationships between historical eras, individuals, and their works. Beyond traditional biographies, it features an interactive **Fun Facts** section, highlighting curious, lesser-known, and sometimes humorous real-life events from the lives of these remarkable individuals.

Great Minds combines historical knowledge with modern web technologies to make history accessible, engaging, and entertaining.

---

## Live Demo

The application is deployed and accessible at:

🔗 https://great-minds.onrender.com/

> **Note:** The free Render hosting tier may take up to 50 seconds to wake up when receiving the first request after a period of inactivity.

---

## Tech Stack

| Category | Technologies |
|---|---|
| Backend | Python, Django |
| REST API | Django REST Framework |
| Authentication | Django Authentication, JWT |
| Database | PostgreSQL |
| Caching & Message Broker | Redis |
| Asynchronous Tasks | Celery, Celery Beat |
| API Documentation | drf-spectacular, Swagger UI |
| Filtering | django-filter |
| Frontend | HTML, CSS, Tailwind CSS, JavaScript |
| Media Storage | Cloudinary |
| Static Files | WhiteNoise |
| WSGI Server | Gunicorn |
| Deployment | Render |
| Version Control | Git, GitHub |

---

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/IvanovTech24/Great-Minds.git
cd Great-Minds
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

On Windows:

```bash
.venv\Scripts\activate
```

On macOS / Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file based on the provided `.env.example` file.

Configure the required environment variables, including:

- Database credentials.
- Cloudinary API credentials.
- Redis connection URL.
- Other application-specific settings.

Make sure that your `.env` file is not committed to version control.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Run the development server

```bash
python manage.py runserver
```

### 7. Access the application

- **Local:** http://127.0.0.1:8000/
- **Deployed:** https://great-minds.onrender.com/

---

## Project Structure

The project follows a modular Django architecture, separating responsibilities into dedicated applications.

```text
Great_Minds/
│
├── core/                  # Main application, middleware and shared logic
├── accounts/              # Custom User, Profiles, Favorites and authentication
├── api/                   # Django REST Framework endpoints
├── encyclopedia/          # Historical figures, eras, quotes and influences
├── gallery/               # Artworks, inventions and categories
│
├── great_minds/           # Main project configuration and Celery setup
│
├── media/                 # Locally uploaded media files (not tracked by Git)
├── static/                # Static files (CSS, images and favicon)
├── templates/             # Global and application-specific templates
│
├── .env                   # Environment variables (not tracked by Git)
├── .env.example           # Example environment configuration
├── .gitignore
├── build.sh               # Render deployment build script
├── Procfile               # Process definition for deployment
├── manage.py
├── requirements.txt       # Python dependencies
└── README.md
```

---

## Contents

### Setup Tutorials
- [Project Setup Instructions](docs/project_setup.md)

### Project Documentation
- [Project Overview](#project-overview)
- [Live Demo](#live-demo)
- [Tech Stack](#tech-stack)
- [Setup Instructions](#setup-instructions)
- [Project Structure](#project-structure)
- [Key Components](#key-components)
- [Architecture & Code Reusability](#architecture--code-reusability)
- [Custom Template Tags & Filters](#custom-template-tags--filters)
- [Form Validation & User Experience](#form-validation--user-experience)
- [Deployment](#deployment)
- [Testing](#testing)
- [Justification of Design Decisions](#justification-of-design-decisions)
- [Future Roadmap](#future-roadmap)
- [License & Educational Purpose](#license--educational-purpose)

---

## Key Components

### 1. Data Architecture & Relationships

The application uses Django ORM to represent historical entities and their relationships.

- **Era & Category:** Provide a taxonomic structure for historical periods and types of works (e.g., Renaissance, Baroque, Painting, Music, Science).
- **Person:** The central model representing a historical figure. Each person is associated with an `Era` through a `ForeignKey` and includes a `fun_fact` field for interesting historical trivia.
- **Work:** Represents a masterpiece or invention. It is linked to a `Person` through a `ForeignKey` and to one or more `Category` objects through a `ManyToManyField`.
- **Influence:** A self-referential model using two `ForeignKey` relationships to `Person`, mapping intellectual and historical influences between individuals.
- **Quote:** Stores famous sayings and quotations, linked to their respective historical figures through a `ForeignKey`.
- **CustomUser & Profile:** Extend the authentication system with a custom user model and a related profile through a `OneToOneField`. Profiles support additional information such as biography and avatar.
- **Favorite:** A Many-to-Many through model connecting users with their favorite historical figures, allowing explicit control over the relationship.

### 2. User Authentication & Profiles

The `accounts` application provides user management functionality:

- User registration.
- Login and logout.
- Profile editing.
- Custom user model.
- User avatars and profile information.
- Secure access to private user functionality.

### 3. Favorites System

Registered users can add historical figures to their personal favorites list.

- A dedicated `Favorite` model linking users and historical figures through ForeignKey relationships.
- A database-level unique constraint prevents duplicate favorites.
- Toggle functionality for adding and removing favorites.
- Visual feedback in the user interface.

### 4. User Dashboard

The application provides a private dashboard where authenticated users can:

- View personal statistics.
- Search their own contributions.
- Manage their created objects.
- Access their personalized content.

### 5. REST API

The project includes a RESTful API implemented with **Django REST Framework**.

Key features include:

- Full CRUD operations for supported resources.
- JWT Authentication.
- Filtering, searching, and ordering using `django-filter`.
- Custom permissions through `IsOwnerOrEditorOrReadOnly`.
- Automatic API schema generation and interactive documentation using `drf-spectacular` and Swagger UI.

### 6. Asynchronous Tasks (Celery + Redis)

Celery and Redis are integrated to handle background operations without blocking the main application.

Implemented asynchronous tasks include:

- **Welcome Email:** Automatically sent after successful user registration.
- **Quote of the Day:** A daily scheduled task managed by Celery Beat.
- **Daily Stats Report:** Automatically generated and sent to administrators.

Redis is used as the Celery message broker, while Celery workers execute background tasks independently of incoming HTTP requests.

### 7. Cloud Media Storage

The application uses **Cloudinary** for storing and managing uploaded media files.

Media assets include:

- Historical portraits.
- User profile avatars.
- Images of artworks and inventions.

This approach separates media storage from the application server and supports deployment on cloud infrastructure.

### 8. Custom Middleware

A custom request logging middleware measures request execution time and adds an `X-Response-Time` HTTP header to responses.

This provides basic performance monitoring and helps identify potentially slow requests.

### 9. Search, Filtering & Pagination

The application provides efficient data navigation through:

- Search by historical figure's name.
- Filtering by historical era.
- Pagination with 6 people per page.
- Pagination with 10 items per page for quotes and influences.

### 10. Query Optimization

Django ORM query optimization techniques are used to reduce unnecessary database queries and prevent the N+1 query problem.

The application utilizes:

- `select_related()` for retrieving related objects through ForeignKey and OneToOne relationships.
- `prefetch_related()` for efficiently retrieving ManyToMany and reverse relationships.

These techniques improve database efficiency and application performance.

---

## Architecture & Code Reusability

The application uses reusable abstract model mixins to reduce code duplication and maintain consistent behavior across different Django applications.

### Abstract Model Mixins

Two abstract model mixins are implemented in the `core` application:

- **`SluggedModelMixin`** – Automatically generates URL-friendly slugs based on a configurable source field. It also provides duplicate slug validation.
- **`AuthoredModelMixin`** – Adds common ownership and timestamp fields to models, including `created_by`, `created_at`, and `updated_at`.

These mixins are reused across the `accounts`, `encyclopedia`, and `gallery` applications.

### Ownership & Permissions

The application implements ownership-based access control.

- `AuthorRequiredMixin` restricts content creation to authenticated users.
- `OwnerOrEditorRequiredMixin` controls access to update and delete operations.
- `IsOwnerOrEditorOrReadOnly` provides custom permission handling for REST API endpoints.

This approach separates content ownership from editing permissions and promotes reusable authorization logic.

### Database Constraints

Django database constraints are used to enforce data integrity:

- `unique_user_person_favorite` prevents users from adding the same historical figure to their favorites more than once.
- `unique_influence_pair` prevents duplicate influence relationships between the same two historical figures.

## Custom Template Tags & Filters

Custom template tags and filters help keep presentation logic reusable and maintainable.

The project includes:

- **`get_lifespan`** – A custom filter that formats a person's lifespan (e.g., `1452 – 1519`).
- **`person_card`** – A reusable inclusion tag for rendering historical figure cards across different templates.
- **`is_favorite`** – A custom filter that checks whether a historical figure belongs to the current user's favorites.

These components follow the **DRY (Don't Repeat Yourself)** principle and help keep templates clean and modular.

---

## Form Validation & User Experience

The application implements custom validation logic to maintain data integrity and provide a consistent user experience.

### Custom Form Validation

Forms use custom `clean_*` methods to validate user input.

Examples include:

- Preventing a person's death year from being earlier than their birth year.
- Preventing birth years from being set in the future.
- Preventing a person from influencing themselves.
- Validating relationships and submitted data before saving.

### Read-only Fields

The `PersonForm` includes a read-only `full_name` field that automatically displays the concatenation of the person's first and last name, preventing manual modification.

### UI/UX

- Mobile-first responsive design.
- Tailwind CSS for styling.
- Reusable and consistent UI components.
- Confirmation step before deleting objects.
- Custom 404 and 500 error pages.

---

## Deployment

The application is deployed on **Render** and uses several external services to provide a production-ready environment.

| Service / Technology | Purpose |
|---|---|
| Render | Application hosting and deployment |
| PostgreSQL | Production database |
| Upstash Redis | Celery message broker |
| Cloudinary | Cloud media storage |
| Gunicorn | WSGI application server |
| WhiteNoise | Static file serving |
| Celery | Background task execution |
| Celery Beat | Periodic task scheduling |

The deployment process uses:

- `build.sh` for installing dependencies and preparing the application.
- `Procfile` for defining application processes.
- Environment variables for managing sensitive configuration.
- PostgreSQL for persistent database storage.
- Cloudinary for persistent media storage.

---

## Testing

The project includes **21 unit and integration tests** covering essential application functionality.

The test suite covers:

- Models and their relationships.
- Form validation.
- Views and application behavior.
- REST API endpoints and functionality.

To execute the tests, run:

```bash
python manage.py test
```

---

## Justification of Design Decisions

### Modular Architecture

The project is divided into dedicated Django applications, each responsible for a specific area of functionality.

- `core` handles global site functionality, shared logic and middleware.
- `accounts` manages users, profiles and favorites.
- `api` exposes application functionality through REST endpoints.
- `encyclopedia` manages historical figures, eras, quotes and influences.
- `gallery` manages artworks, inventions and categories.

This structure follows the **Separation of Concerns** principle and makes the application easier to maintain, test and extend.

### Database Relationships

Django ORM relationships are used to avoid data duplication and represent real-world connections accurately.

- `ForeignKey` represents hierarchical relationships.
- `OneToOneField` connects each user to an individual profile.
- `ManyToManyField` represents complex relationships, such as works belonging to multiple categories.
- A dedicated `Favorite` model manages the relationship between users and historical figures.
- Self-referential relationships model intellectual influences between historical figures.

### Class-Based Views & OOP

The project makes extensive use of Django's Class-Based Views (CBVs).

Generic views such as `ListView`, `DetailView`, `CreateView`, `UpdateView`, and `DeleteView` are customized and extended to implement CRUD functionality.

Inheritance, mixins, and method overriding help reduce code duplication and promote reusable application logic.

### Performance & Scalability

Several architectural decisions improve performance and prepare the application for future growth:

- Database query optimization through `select_related()` and `prefetch_related()`.
- Pagination for large datasets.
- Asynchronous background processing with Celery.
- Redis as a message broker.
- Cloud-based media storage through Cloudinary.

### Separation of Backend and API

Django REST Framework provides a dedicated API layer, separating data access and API functionality from the traditional server-rendered frontend.

JWT authentication and custom permissions provide controlled access to protected API resources.

---

## Future Roadmap

Although the application already includes advanced functionality, there are several opportunities for future improvements:

- **User Contributions:** Allow registered users to suggest new historical figures and submit additional facts for moderation.
- **Interactive Media:** Integrate short-form video content, such as YouTube Shorts, into historical figure profiles.
- **Historical News Feed:** Introduce a dynamic section featuring historical discoveries, anniversaries and significant events.
- **Community Engagement:** Implement a voting system for selecting the "Person of the Month".
- **Events & Performances Integration:** Connect historical figures and their works with real-world cultural events, such as concerts featuring compositions by Bach or Mozart.
- **Personal Media Galleries:** Extend historical figure profiles with dedicated galleries containing multiple images.
- **Dashboard Analytics:** Introduce charts and graphs to visualize application and user statistics.
- **Data Export:** Allow users to export their personal data in CSV and PDF formats.

---

## License & Educational Purpose

Great Minds was developed as part of the **Django Advanced course at SoftUni**.

The project serves as an educational application and a personal portfolio piece, demonstrating practical knowledge of Python, Django, REST API development, database architecture, asynchronous processing, testing, and cloud deployment.