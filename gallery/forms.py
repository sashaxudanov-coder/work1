from django import forms

from .data import GENRES


class GenreForm(forms.Form):
    genre = forms.ChoiceField(label="Жанр", choices=GENRES.items())
