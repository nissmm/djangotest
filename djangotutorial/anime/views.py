from django.shortcuts import render, redirect
from anime.forms import GenreForm, AnimeForm
from anime.models import Genres, Anime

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

def create_anime(request):
    form = AnimeForm()
    if request.method == "GET":
        return render(request, "anime/create_anime.html", {"form" : form})
    if request.method == "POST":
        form = AnimeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("anime:anime_list")

def anime_list(request):
    anime = Anime.objects.all()
    return render(request, "anime/anime.html", {"anime" : anime})
