# Mini Library — Django Practice Notes

## Part 1: Concepts

Django is a high-level, open-source Python web framework, not a programming language. It provides reusable components, tools, and conventions to simplify web development.

### 1. Django and Batteries Included

The term "batteries included" means that Django provides many built-in features, such as authentication, ORM, URL routing, and an admin panel, so developers do not need to implement everything from scratch.

### 2. MVT Architecture

MVT stands for Model–View–Template. The main purpose of this architecture is separation of concerns, where each component has a specific responsibility.

- Model (`models.py`): Responsible for data structure and database interaction.
- View (`views.py`): Responsible for request handling, application logic, and returning responses.
- Template (`templates/` directory): Responsible for presentation and HTML rendering.

A template is not necessary for every request because a view can return JSON or plain text directly.

Django's View is similar to the Controller in MVC, while Django's Template corresponds to the View in MVC.

### 3. Request and Response Lifecycle

1. The browser sends an HTTP GET request to `/books/3/`.
2. The web server passes the request to Django.
3. Django constructs an `HttpRequest` object containing the request information.
4. The request passes through the middleware components.
5. The URL resolver checks the URL patterns in `urls.py` and finds the matching route.
6. Django extracts `book_id` from the URL, converts it into an integer, and passes it with the request object to the `book_detail` view function.
7. The view executes the application logic and searches the `BOOKS` list for the requested book.
8. If the book exists, the view returns an `HttpResponse` containing its information. Otherwise, it raises an `Http404` exception.
9. The resulting response passes through middleware in reverse order.
10. The web server sends the HTTP response back to the browser.

### 4. Django Core Files

- **manage.py:** The command-line entry point for managing a Django project, such as running the server, applying migrations, and creating applications.
- **settings.py:** Contains the global configuration of the Django project.
- **urls.py:** Defines URL patterns and determines which view handles an incoming request.
- **views.py:** Contains views responsible for processing requests, executing application logic, and returning HTTP responses.
- **models.py:** Defines the application's data structure and provides database interaction through Django's ORM.

## Part 2: Project Configuration

- **DEBUG:** Provides detailed error information during development. It should be disabled in production to avoid exposing sensitive application information.
- **ALLOWED_HOSTS:** Defines which HTTP hostnames and IP addresses Django accepts.
- **ROOT_URLCONF:** Specifies the Python module containing the project's root URL configuration.
- **DATABASES:** Contains the database connection configuration, including the database engine, name, and other connection settings. Django uses SQLite by default.
