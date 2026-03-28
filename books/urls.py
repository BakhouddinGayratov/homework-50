from django.urls import path
from .views import book_list, delete_book

urlpatterns = [
    path('book/<int:pk>/delete/', delete_book, name='book_delete'),
    path('', book_list, name='book_list'),
]

