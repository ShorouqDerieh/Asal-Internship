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

Implemented sorting by publication year using the `sort` query parameter, Python's `sorted()` function, and a lambda expression. The original BOOKS list remains unchanged.

### Custom Middleware

Implemented and tested custom middleware that measures request processing time using `time.perf_counter()`. The middleware logs the HTTP method, request path, and duration in milliseconds.

### Pagination

Implemented optional pagination using the `page` and `size` query parameters. List slicing is used to retrieve the requested subset of books, with validation for missing and invalid parameters. Sorting is performed before pagination.

### Code Refactoring

Applied the DRY principle by extracting repeated book formatting into a reusable helper function. Improved ID generation, input validation, and code readability.

## Conclusion

This assignment provided practical experience with Django fundamentals, including MVT architecture, URL routing, function-based views, HTTP request and response handling, named URLs, decorators, middleware, input validation, sorting, and pagination.

All seven mandatory test cases passed successfully. The implementation was also refactored to improve code reusability, readability, and maintainability.

The application currently uses an in-memory data structure rather than a persistent database. Database integration and Django ORM operations will be explored in future exercises.
