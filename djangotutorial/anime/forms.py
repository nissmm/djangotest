from django import forms
from anime.models import Genres

class GenreForm(forms.ModelForm):
    class Meta:
        model = Genres
        fields = "__all__"


