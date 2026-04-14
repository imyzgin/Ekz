from django.shortcuts import render, get_object_or_404
from .models import Author, Book, Genre

def book_list(request):
    books = Book.objects.all()
    return render(request, 'book_list.html', {'books': books})

def author_list(request):
    authors = Author.objects.all()
    return render(request, 'author_list.html', {'authors': authors})

def author_detail(request, author_id):
    author = get_object_or_404(Author, id=author_id)
    books = Book.objects.filter(author=author)
    return render(request, 'author_detail.html', {'author': author, 'books': books})

def genre_list(request):
    genres = Genre.objects.all()
    return render(request, 'genre_list.html', {'genres': genres})

def genre_books(request, genre_id):
    genre = get_object_or_404(Genre, id=genre_id)
    books = Book.objects.filter(genres=genre)
    return render(request, 'genre_books.html', {'genre': genre, 'books': books})