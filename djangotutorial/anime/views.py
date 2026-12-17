from django.shortcuts import render, redirect
from anime.forms import GenreForm
from anime.models import Genres

def create_genre(request):
    form = GenreForm()
    if request.method == "GET":
        return render(request, "anime/create_genres.html", {"form" : form})
    if request.method == "POST":
        form = GenreForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("anime:genre_list")

def genre_list(request):
    
    # SELECT * FROM anime_genres
    genres = Genres.objects.all()
    return render(request, "anime/genres.html", {"genres" : genres})
