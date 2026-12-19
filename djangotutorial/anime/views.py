from django.shortcuts import render, redirect
from anime.forms import GenreForm, AnimeForm, StudioForm
from anime.models import Genres, Anime, Studio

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
    animes= Anime.objects.all()
    return render(request, "anime/anime.html", {"animes" : animes})

def create_studio(request):
    form = StudioForm()
    if request.method == "GET":
        return render(request, "anime/create_studio.html", {"form" : form})
    if request.method == "POST":
        form = StudioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("anime:studio_list")

def studio_list(request):
    studios = Studio.objects.all()
    return render(request, "anime/studio.html", {"studios" : studios})

def delete_anime(request, pk):
    # select * from anime where id=pk
    #delete from anime where id=pk
    Anime.objects.get(pk=pk).delete()
    return redirect("anime:anime_list")
