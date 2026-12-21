from django.urls import path
from . import views
app_name = 'books'
urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('<int:book_id>/', views.book_detail, name='book_detail'),
    path('genre/<slug:genre>/', views.books_by_genre, name='books_by_genre'),
    path('year/<int:year>/', views.books_after_year, name='books_after_year'),
    path('api/', views.book_api, name='book_api'),
    path('search/', views.search, name='search'),
    path('random/', views.random_book, name='random_book'),
    path('debug/', views.request_info, name='request_info'),
    path('add/', views.add_book, name='add_book'),
]