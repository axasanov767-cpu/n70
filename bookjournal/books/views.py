from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404
from .models import Book

def book_list(request):
    books = Book.objects.all()
    return render(request, 'books/list.html', {'books': books})

def add_book(request):
    if request.method == 'POST':
        Book.objects.create(
            title=request.POST['title'],
            author=request.POST['author'],
            pages=request.POST['pages'],
            start_date=request.POST['start_date'],
            end_date=request.POST['end_date'],
        )
        return redirect('/')
    return render(request, 'books/add.html')

def edit_book(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        book.title = request.POST['title']
        book.author = request.POST['author']
        book.pages = request.POST['pages']
        book.start_date = request.POST['start_date']
        book.end_date = request.POST['end_date']
        book.save()
        return redirect('/')
    return render(request, 'books/edit.html', {'book': book})

def delete_book(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('/')
