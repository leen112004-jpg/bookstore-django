from django import forms
from .models import Book


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'edition', 'author', 'publication_year']


class BookSearchForm(forms.Form):
    title = forms.CharField(required=False, max_length=200)
    publication_year = forms.IntegerField(required=False)