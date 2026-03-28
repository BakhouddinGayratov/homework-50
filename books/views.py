from django.shortcuts import render, get_object_or_404, redirect

# Create your views here.

from django.shortcuts import render
from .models import Book




def delete_book(request, pk):
    book = get_object_or_404(Book, pk=pk)

    if request.method == "POST":
        book.delete()

    return redirect('book_list')




def book_list(request):
    books = Book.objects.all()
    return render(request, 'book_list.html', {'books': books})
