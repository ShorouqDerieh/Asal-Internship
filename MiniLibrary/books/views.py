import random

from django.http import HttpResponse, JsonResponse, Http404
from django.shortcuts import redirect
from django.urls import reverse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt

BOOKS = [
    {"id": 1, "title": "Clean Code", "author": "Robert Martin", "year": 2008, "genre": "programming"},
    {"id": 2, "title": "1984", "author": "George Orwell", "year": 1949, "genre": "fiction"},
    {"id": 3, "title": "Dune", "author": "Frank Herbert", "year": 1965, "genre": "fiction"},
    {"id": 4, "title": "Fluent Python", "author": "Luciano Ramalho", "year": 2015, "genre": "programming"},
]

def format_book(book):
    return (
        f"ID: {book['id']}, "
        f"Title: {book['title']}, "
        f"Author: {book['author']}, "
        f"Year: {book['year']}, "
        f"Genre: {book['genre']}"
    )

def text_response(books, empty_message, status=200):
    if not books:
        return HttpResponse(empty_message, status=status, content_type="text/plain; charset=utf-8")
    return HttpResponse("\n".join(format_book(b) for b in books), content_type="text/plain; charset=utf-8")

def book_list(request):
    return text_response(BOOKS, "No books available", status=404)

def book_detail(request, book_id):
    for book in BOOKS:
        if book["id"] == book_id:
            return HttpResponse(format_book(book), content_type="text/plain; charset=utf-8")
    raise Http404("Book not found")

def books_by_genre(request, genre):
    for book in BOOKS:
        if book["genre"].lower() == genre.lower():
            return HttpResponse(format_book(book), content_type="text/plain; charset=utf-8")
    return HttpResponse("No books found for this genre", status=404)

def books_after_year(request, year):
    for book in BOOKS:
        if book["year"] > year:
            return HttpResponse(format_book(book), content_type="text/plain; charset=utf-8")
    return HttpResponse("No books found after this year", status=404)

def book_api(request):
    sort_by = request.GET.get("sort")
    books = BOOKS

    if sort_by == "year":
        books = sorted(BOOKS, key=lambda book: book["year"])

    page = request.GET.get("page")
    size = request.GET.get("size")

    if page is not None or size is not None:

        if page is None or size is None:
            return JsonResponse(
                {"error": "Both page and size are required"},
                status=400
            )

        try:
            page = int(page)
            size = int(size)
        except ValueError:
            return JsonResponse(
                {"error": "Invalid pagination parameters"},
                status=400
            )

        if page < 1 or size < 1:
            return JsonResponse(
                {"error": "Page and size must be positive integers"},
                status=400
            )

        total = len(books)
        pages = (total + size - 1) // size

        if page > max(pages, 1):
            return JsonResponse({
                "error": "Requested page is out of range",
                "total": total,
                "pages": pages
            }, status=404)

        start = (page - 1) * size
        end = start + size

        return JsonResponse({
            "total": total,
            "pages": pages,
            "page": page,
            "size": size,
            "books": books[start:end]
        })

    return JsonResponse(books, safe=False)

def search(request):
    query = request.GET.get("q", "").strip().lower()

    if not query:
        return HttpResponse(
            "No search query provided",
            status=400,
            content_type="text/plain; charset=utf-8"
        )
    for book in BOOKS:
        if query in book["title"].lower() or query in book["author"].lower():
            return HttpResponse(format_book(book), content_type="text/plain; charset=utf-8")
    return HttpResponse("No books found matching the search query", status=404)

def random_book(request):
    book = random.choice(BOOKS)
    return redirect("books:book_detail", book_id=book["id"])

def request_info(request):
    result=f"Method: {request.method}\n"
    result+=f"Path: {request.path}\n"       
    result+=f"GET parameters: {request.GET}\n"
    result+=f"User-Agent: {request.headers.get('User-Agent', 'Unknown')}\n"
    return HttpResponse(result, content_type="text/plain; charset=utf-8")

@csrf_exempt
@require_POST
def add_book(request):
    title = request.POST.get("title", "").strip()
    author = request.POST.get("author", "").strip()
    year = request.POST.get("year", "0")
    genre = request.POST.get("genre", "unknown")

    if not title or not author:
        return HttpResponse("Title and author are required", status=400)

    try:
        year = int(year)
    except ValueError:
        return HttpResponse("Invalid year", status=400)

    new_book = {
        "id": max((book["id"] for book in BOOKS), default=0) + 1,
        "title": title,
        "author": author,
        "year": year,
        "genre": genre
    }

    BOOKS.append(new_book)

    return HttpResponse(
        f"Book '{title}' added successfully!",
        content_type="text/plain; charset=utf-8",
        status=201
    )

def home(request):
        result = "<h1>Welcome to Mini Library</h1>"
        result+=f'<a href="{reverse("books:book_list")}">View All Books</a><br>'
        result+=f'<a href="{reverse("books:book_detail", kwargs={"book_id": 3})}">View Book Detail (Book ID 3)</a><br>'
        result+=f'<a href="{reverse("books:books_by_genre",kwargs={"genre":"fiction"})}">View Book By Genre (Book Genre:fiction)</a><br>'
        result+=f'<a href="{reverse("books:book_api")}">View Books API</a><br>'
        result+=f'<a href="{reverse("books:random_book")}">View Random Book</a><br>'
        result += f'<a href="{reverse("books:books_after_year", kwargs={"year": 2000})}">Books After 2000</a><br>'
        result += f'<a href="{reverse("books:search")}?q=dune">Search Books</a><br>'
        result += f'<a href="{reverse("books:request_info")}">Request Information</a><br>'
        result += f'<a href="{reverse("books:add_book")}">Add Book (POST only)</a><br>'
        return HttpResponse(result, content_type="text/html")