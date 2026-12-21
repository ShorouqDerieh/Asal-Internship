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
- **SECRET_KEY:** Loaded from the `DJANGO_SECRET_KEY` environment variable instead of being hardcoded in the source code. This improves security and separates sensitive configuration from application code.

### Environment Setup

Before running the project, activate the virtual environment and configure the secret key using PowerShell:

    .\.venv\Scripts\Activate.ps1
    $env:DJANGO_SECRET_KEY = python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
    python manage.py runserver

The environment variable is available within the current terminal session.

## Part 6: Testing and Observations

### Test 1: Nonexistent Book — `/books/99/`

**Result:** 404 Not Found — Passed.

Django successfully matched the URL pattern and passed `book_id=99` to the `book_detail()` view. Since no book with this ID existed in the fake database, the view raised an `Http404` exception.

This is a view-level 404, not a URL routing error.

### Test 2: Invalid Path Parameter — `/books/abc/`

**Result:** 404 Not Found — Passed.

The URL did not match any registered URL pattern because the `<int:book_id>` path converter only accepts non-negative integers, while `abc` is a string containing letters.

Django returned a 404 response without executing the `book_detail()` view. This is a routing-level 404.

### Test 3: Missing Search Query — `/books/search/`

**Result:** 400 Bad Request — Passed.

The URL successfully matched the search view. However, the client did not provide the required `q` query parameter. The view detected the missing input and returned a 400 response.

### Test 4: Random Book Redirect — `/books/random/`

**Result:** 302 Found followed by 200 OK — Passed.

The `random_book()` view randomly selected book ID 2 and returned a redirect response. The browser then automatically sent a new GET request to `/books/2/`, which successfully returned the selected book.

This demonstrates that redirection instructs the client to send a new HTTP request rather than directly calling another view.

### Test 5: HTTP Method Restriction — `/books/add/`

**Result:** 405 Method Not Allowed — Passed.

Django successfully matched the URL pattern. However, the `@require_POST` decorator rejected the GET request because the endpoint only accepts POST requests. The body of the view was not executed.

### Test 6: Add a Book Using Postman

**Result:** 201 Created — Passed.

A POST request was sent to `/books/add/` using Postman with x-www-form-urlencoded data. The view retrieved the submitted fields through `request.POST`, created a new book dictionary, and appended it to the BOOKS list.

The new book was successfully retrieved through `/books/5/`.

Since the application uses an in-memory list rather than a persistent database, newly added books will be lost when the server restarts.

### Test 7: DEBUG Mode

**Result:** Passed.

After setting `DEBUG=False` and configuring `ALLOWED_HOSTS`, Django displayed a generic 404 error page instead of the detailed debugging page.

This demonstrates the importance of disabling DEBUG in production to avoid exposing internal application information to users.

## Bonus Features

### Sorting

Implemented sorting by publication year on the `/books/api/` endpoint using the `sort` query parameter, Python's `sorted()` function, and a lambda expression.

Example: `/books/api/?sort=year`

The original BOOKS list remains unchanged.

### Custom Middleware

Implemented custom middleware that measures request processing time using `time.perf_counter()`.

Python's logging module is used instead of print statements to record the HTTP method, request path, and duration in milliseconds at the INFO level.

Logging is configured in settings.py to provide centralized control over log output.

### Pagination

Implemented optional pagination on the `/books/api/` endpoint using the `page` and `size` query parameters.

Example: `/books/api/?page=1&size=2`

List slicing is used to retrieve the requested subset of books. Missing, invalid, and non-positive pagination parameters return a 400 Bad Request response.

Paginated responses include the following metadata:

- total: Total number of books.
- pages: Total number of available pages.
- page: Current page number.
- size: Number of books per page.
- books: Books included in the requested page.

Requests beyond the available page range return a 404 response with an explanatory message and pagination totals.

Sorting is performed before pagination.

### Code Refactoring

Applied the DRY principle by extracting repeated book formatting and text response generation into reusable helper functions.

- format_book(): Formats an individual book.
- text_response(): Generates a plain-text response for a collection of books and handles empty results.

Used list comprehensions for filtering and join() for efficient string construction.

These changes improve code reusability, readability, separation of responsibilities, and maintainability.

## Code Review Improvements

Following code review feedback, the following improvements were implemented:

### URL Validation

Replaced the str path converter with the slug converter for the genre endpoint to enforce stricter URL parameter validation.

The slug converter accepts ASCII letters, numbers, hyphens, and underscores.

### Character Encoding

Explicitly specified UTF-8 encoding for plain-text HTTP responses using:

    text/plain; charset=utf-8

This ensures consistent interpretation of text responses by clients.

### Security and Configuration

Removed the hardcoded Django secret key and replaced it with an environment variable.

This prevents sensitive configuration from being stored directly in the source code.

### Logging

Replaced print statements in the request timing middleware with Python's logging module, providing configurable log levels and centralized logging.

### Code Cleanup

Removed unnecessary auto-generated documentation comments from the project's root URL configuration.

### Automated Testing

Added an automated test using Django's SimpleTestCase and built-in test client.

The test verifies that requesting a nonexistent book through `/books/99/` returns HTTP 404.

SimpleTestCase is used because the application currently relies on in-memory data rather than database operations.

Run the automated tests using:

    python manage.py test books

## Conclusion

This assignment provided practical experience with Django fundamentals, including MVT architecture, URL routing, function-based views, HTTP request and response handling, named URLs, decorators, middleware, input validation, sorting, and pagination.

All seven mandatory manual test cases passed successfully.

Following code review feedback, the implementation was improved through code refactoring, stricter URL validation, explicit character encoding, pagination metadata, structured logging, environment-based secret management, and automated testing.

These improvements strengthened code quality, security, readability, maintainability, and API consistency.

The application currently uses an in-memory data structure rather than a persistent database. Database integration and Django ORM operations will be explored in future exercises.
