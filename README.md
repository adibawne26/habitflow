# HabitFlow

HabitFlow is a personal habit-tracking web application built with Django and JavaScript. It allows authenticated users to create and manage their own habits and record whether they have completed a habit on the current day. The application was developed as the final project for Harvard University's CS50's Web Programming with Python and JavaScript (CS50W).

The application provides a simple interface where users can register for an account, log in, create habits, view their existing habits, edit them, and mark them as completed for the current day. Habit completion is stored in the database using a separate habit log, allowing the application to keep track of completion status rather than simply changing information displayed on the page.

HabitFlow uses Django for the backend, including authentication, database models, URL routing, views, and template rendering. SQLite is used as the database during development. JavaScript is used on the frontend for asynchronous habit completion, allowing users to toggle a habit's completion status without requiring the entire page to reload. CSS is used to provide a responsive layout that remains usable on smaller mobile screens.

## Distinctiveness and Complexity

HabitFlow is sufficiently distinct from the other projects in CS50W because it is a personal productivity and habit-tracking application rather than a social network, discussion platform, email application, wiki, or e-commerce website. Project 4, Network, focuses on users creating posts, following other users, and liking content. HabitFlow has a fundamentally different purpose: it allows an individual user to create personal habits and record daily completion of those habits. Users do not follow other users, publish posts, interact socially, or purchase products.

The application is also distinct from the e-commerce functionality of Project 2. HabitFlow does not contain products, shopping carts, orders, payments, listings, auctions, or purchasing functionality. Its data represents personal habits and their completion history rather than items being offered for sale.

The project is more complex than a basic CRUD application because it uses multiple related Django models and connects persistent completion records to individual habits and authenticated users. The `Habit` model belongs to a specific Django user, while the `HabitLog` model records completion information for individual habits on specific dates. A uniqueness constraint prevents multiple completion records from being created for the same habit on the same date.

Authentication is integrated throughout the application so that users can only access and manage their own habits. The habit views use Django's authentication system and filter database queries using the currently authenticated user. The edit functionality also verifies ownership before allowing a habit to be changed.

JavaScript provides asynchronous interaction for the daily completion feature. Instead of submitting a normal HTML form and reloading the page, the frontend sends a `fetch()` request to Django. Django updates the corresponding `HabitLog` and returns a JSON response. JavaScript then updates the completion button displayed on the page based on the returned state. This demonstrates communication between the JavaScript frontend and Django backend without a full page reload.

The application is also mobile-responsive. The interface includes the viewport configuration and responsive CSS rules so that the habit list, forms, buttons, and other content remain usable on smaller screens. The application was tested using a mobile-sized browser viewport.

Together, these features demonstrate Django models and relationships, authentication, protected views, database operations, CRUD functionality, asynchronous JavaScript requests, JSON responses, frontend DOM updates, CSRF protection, and responsive web design.

## Files and Their Contents

### `manage.py`

The standard Django management script used to run development commands such as starting the development server, creating migrations, applying migrations, and checking the project.

### `requirements.txt`

Contains the Python dependency required by the application:

- Django 6.1

### `db.sqlite3`

The SQLite database used during development. It stores application data including users, habits, and habit completion records.

### `habitflow/settings.py`

Contains the main Django project configuration, including installed applications, middleware, templates, database configuration, static files configuration, and authentication settings.

### `habitflow/urls.py`

The main URL configuration for the Django project. It connects the project-level URL configuration with the `habits` application.

### `habitflow/asgi.py`

Provides the ASGI configuration used when deploying the Django project with an ASGI-compatible server.

### `habitflow/wsgi.py`

Provides the WSGI configuration used when deploying the Django project with a WSGI-compatible server.

### `habitflow/__init__.py`

Marks the `habitflow` directory as a Python package.

### `habits/models.py`

Defines the application's database models.

The `Habit` model stores the user's habits, including the associated user, habit name, description, and creation timestamp.

The `HabitLog` model stores daily completion records for habits. It connects each log to a habit and stores the date and whether the habit was completed.

### `habits/views.py`

Contains the application's backend logic.

The views handle displaying a user's habits, registering users, authenticating users, logging users out, creating habits, completing or uncompleting habits, and editing habits.

The habit-related views ensure that users can only access or modify habits belonging to their own account.

### `habits/urls.py`

Contains URL routes for the `habits` application, including the home page, authentication routes, habit creation, habit completion, and habit editing.

### `habits/admin.py`

Contains the Django admin configuration for the application.

### `habits/apps.py`

Contains the Django application configuration for the `habits` app.

### `habits/tests.py`

The test module generated for the Django application. It is available for application testing and extension.

### `habits/migrations/`

Contains Django migration files used to create and update the database structure for the application's models.

`0001_initial.py` creates the initial `Habit` model, while `0002_habitlog.py` creates the `HabitLog` model.

### `habits/templates/habits/index.html`

The main HabitFlow page. It displays the authenticated user's habits, their descriptions and creation timestamps, and provides controls for completing and editing habits.

### `habits/templates/habits/create_habit.html`

Contains the form used to create a new habit.

### `habits/templates/habits/edit_habit.html`

Contains the form used to edit an existing habit.

### `habits/templates/habits/login.html`

Provides the login form for existing users.

### `habits/templates/habits/register.html`

Provides the registration form for creating a new user account.

### `habits/static/habits/habits.js`

Contains the frontend JavaScript used for asynchronous habit completion. It sends `fetch()` requests to Django and updates the completion button without reloading the page.

### `habits/static/habits/styles.css`

Contains the CSS used to style the application and provide responsive behavior for smaller screen sizes.

## How to Run the Application

Clone or download the project and navigate to the project directory.

Create and activate a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
