from django.urls import path
from . import views



urlpatterns = [
    path('' , views.index , name='index'),
    path('add/' , views.add_book , name='add_book'),
    path('add' , views.add_book),
    path('books/' , views.books_view , name='books') , 
    path('delete/<int:id>' , views.delete , name='delete'),
    path('update/<int:id>' , views.update , name='update'),
    path('update/<int:id>/' , views.update),
    path('edit/<int:id>/' , views.update , name='edit'),
    path('book/<int:id>/' , views.book_details , name='book_details'),
    path('categories/' , views.categories_view , name='categories'),
    path('categories/delete/<int:id>' , views.delete_category , name='delete_category'),
    path('categories/update/<int:id>' , views.update_category , name='update_category'),
]
