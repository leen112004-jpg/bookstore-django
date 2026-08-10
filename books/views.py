from django.shortcuts import render, redirect, get_object_or_404
from .models import Book, Author
from .forms import BookForm, BookSearchForm


def index(request):
    total_books = Book.objects.count()
    total_authors = Author.objects.count()
    return render(request, 'books/index.html', {
        'total_books': total_books,
        'total_authors': total_authors,
    })


def book_list(request):
    books = Book.objects.all().order_by('title')
    return render(request, 'books/book_list.html', {'books': books})


def book_add(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'books/book_add.html', {'form': form})


def book_detail(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    return render(request, 'books/book_detail.html', {'book': book})


def book_search(request):
    form = BookSearchForm(request.GET or None)
    results = None
    if form.is_valid() and (form.cleaned_data.get('title') or form.cleaned_data.get('publication_year')):
        results = Book.objects.all()
        title = form.cleaned_data.get('title')
        year = form.cleaned_data.get('publication_year')
        if title:
            results = results.filter(title__icontains=title)
        if year:
            results = results.filter(publication_year=year)
    return render(request, 'books/book_search.html', {'form': form, 'results': results})