from django import forms
from anime.models import Genres, Anime, Studio

class GenreForm(forms.ModelForm):
    class Meta:
        model = Genres
        fields = "__all__"

class AnimeForm(forms.ModelForm):
    class Meta:
        model = Anime
        fields = "__all__"

class StudioForm(forms.ModelForm):
    class Meta:
        model = Studio
        fields = "__all__"
