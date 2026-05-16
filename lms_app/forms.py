from django import forms
from .models import Book, Category


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'أدخل اسم التصنيف',
                'required': 'required'
            })
        }


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = [
            'title',
            'author',
            'photo_book',
            'photo_author',
            'pages',
            'price',
            'rental_price',
            'rental_period',
            'status',
            'category'
        ]
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'عنوان الكتاب'
            }),
            'author': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'اسم المؤلف'
            }),
            'photo_book': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),
            'photo_author': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),
            'pages': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'عدد الصفحات',
                'min': '1'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'سعر البيع',
                'min': '0',
                'step': '0.01'
            }),
            'rental_price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'سعر الإستعارة (يومي)',
                'min': '0',
                'step': '0.01'
            }),
            'rental_period': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'فترة الإستعارة بالأيام',
                'min': '1'
            }),
            'status': forms.Select(attrs={
                'class': 'form-control'
            }),
            'category': forms.Select(attrs={
                'class': 'form-control'
            }),
        }    