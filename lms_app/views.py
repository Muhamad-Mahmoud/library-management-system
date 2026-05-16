from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from .models import *
from .forms import BookForm, CategoryForm

# Create your views here.

def get_library_stats():
    books_qs = Book.objects.all()
    return {
        'allbooks': books_qs.count(),
        'allsold': books_qs.filter(status='sold').count(),
        'allrent': books_qs.filter(status='rental').count(),
        'allavailable': books_qs.filter(status='available').count(),
    }


def index(request):
    books = Book.objects.select_related('category').all().order_by('-id')
    categories = Category.objects.annotate(books_count=Count('book')).order_by('name')
    
    # Search logic
    search_query = request.GET.get('search_name')
    if search_query:
        books = books.filter(Q(title__icontains=search_query) | Q(author__icontains=search_query))

    stats = get_library_stats()

    # Calculate total profits
    total_sold = 0
    total_rented = 0
    for book in books:
        if book.status == 'sold' and book.price:
            total_sold += book.price
        elif book.status == 'rental' and book.rental_price:
            total_rented += book.rental_price
    
    total_profit = total_sold + total_rented

    context = {
        'books': books,
        'cat': categories,
        **stats,
        'total_profit': total_profit,
        'total_sold': total_sold,
        'total_rented': total_rented,
    }

    return render(request, 'pages/index.html', context)


def add_book(request):
    form = BookForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('index')

    categories = Category.objects.annotate(books_count=Count('book')).order_by('name')
    context = {
        'form': form,
        'cat': categories,
        **get_library_stats(),
    }
    return render(request, 'pages/add.html', context)


def books_view(request):
    books = Book.objects.select_related('category').all().order_by('-id')
    categories = Category.objects.annotate(books_count=Count('book')).order_by('name')

    # Search logic
    search_query = request.GET.get('search_name')
    if search_query:
        books = books.filter(Q(title__icontains=search_query) | Q(author__icontains=search_query))

    context = {
        'books': books,
        'cat': categories,
        **get_library_stats(),
    }
    return render(request, 'pages/books.html', context)


def delete(request, id):
    book = get_object_or_404(Book, id=id)
    categories = Category.objects.annotate(books_count=Count('book')).order_by('name')
    if request.method == 'POST':
        book.delete()
        return redirect('/')

    context = {
        'cat': categories,
        **get_library_stats(),
    }
    return render(request, 'pages/delete.html', context)


def update(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        book_save = BookForm(request.POST, request.FILES, instance=book)
        if book_save.is_valid():
            book_save.save()
            return redirect('/')
    else:
        book_save = BookForm(instance=book)
    
    categories = Category.objects.annotate(books_count=Count('book')).order_by('name')
    context = {
        'form': book_save,
        'cat': categories,
        **get_library_stats(),
    }
    return render(request, 'pages/update.html', context)


def book_details(request, id):
    book = get_object_or_404(Book, id=id)
    categories = Category.objects.annotate(books_count=Count('book')).order_by('name')
    context = {
        'book': book,
        'cat': categories,
        **get_library_stats(),
    }
    return render(request, 'pages/details.html', context)


def categories_view(request):
    form = CategoryForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('categories')
    
    categories = Category.objects.annotate(books_count=Count('book')).order_by('-id')
    context = {
        'form': form,
        'cat': categories,
        **get_library_stats(),
    }
    return render(request, 'pages/categories.html', context)

def update_category(request, id):
    category = get_object_or_404(Category, id=id)
    form = CategoryForm(request.POST or None, instance=category)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('categories')
    
    categories = Category.objects.annotate(books_count=Count('book')).order_by('-id')
    context = {
        'form': form,
        'cat': categories,
        'category_obj': category,
        **get_library_stats(),
    }
    return render(request, 'pages/update_category.html', context)

def delete_category(request, id):
    category = get_object_or_404(Category, id=id)
    if request.method == 'POST':
        try:
            category.delete()
        except Exception as e:
            # Handle ProtectedError if there are books linked to it
            pass
        return redirect('categories')
    
    categories = Category.objects.annotate(books_count=Count('book')).order_by('-id')
    context = {
        'cat': categories,
        'category_obj': category,
        **get_library_stats(),
    }
    return render(request, 'pages/delete_category.html', context)
