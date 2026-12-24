from django.shortcuts import redirect, render

from anime.forms import AnimeForm, GenreForm, StudioForm
from anime.models import Anime, Genres, Studio


def create_genre(request):
    form = GenreForm()
    if request.method == "GET":
        return render(request, "anime/create_genres.html", {"form": form})
    if request.method == "POST":
        form = GenreForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("anime:genre_list")


def genre_list(request):

    # SELECT * FROM anime_genres
    genres = Genres.objects.all()
    return render(request, "anime/genres.html", {"genres": genres})


def create_anime(request):
    form = AnimeForm()
    if request.method == "GET":
        return render(request, "anime/create_anime.html", {"form": form})
    if request.method == "POST":
        form = AnimeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("anime:anime_list")


def anime_list(request):
    animes = Anime.objects.all()
    return render(request, "anime/anime.html", {"animes": animes})


def create_studio(request):
    form = StudioForm()
    if request.method == "GET":
        return render(request, "anime/create_studio.html", {"form": form})
    if request.method == "POST":
        form = StudioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("anime:studio_list")


def studio_list(request):
    studios = Studio.objects.all()
    return render(request, "anime/studio.html", {"studios": studios})

def delete_anime(request, pk):
    # select * from anime where id=pk
    anime = Anime.objects.get(pk=pk)

    # delete from anime where id=pk
    anime.delete()
    return redirect("anime:anime_list")


def update_anime(request, pk):
    anime = Anime.objects.get(pk=pk)
    
    if request.method == "GET":
        form = AnimeForm(instance=anime)
        return render(request, "anime/create_anime.html", {"form" : form})

    if request.method == "POST":
        form = AnimeForm(request.POST, instance=anime)
        
        if form.is_valid():
            form.save()
            return redirect("anime:anime_list")




def anime_detail(request, pk):
    anime = Anime.objects.get(pk=pk)
    context = {"anime": anime}
    return render(request, "anime/anime_detail.html", context)
 
def delete_genre(request, pk):
    genre = Genres.objects.get(pk=pk)
    genre.delete()
    return redirect("anime:genre_list")

def update_genre(request, pk):
    genre = Genres.objects.get(pk=pk)
    
    if request.method == "GET":
        form = GenreForm(instance=genre)
        return render(request, "anime/create_genres.html", {"form" : form})

    if request.method == "POST":
        form = GenreForm(request.POST, instance=genre)
        
        if form.is_valid():
            form.save()
            return redirect("anime:genre_list")



def genre_detail(request, pk):
    genre = Genres.objects.get(pk=pk)
    context = {"genre" : genre}
    return render(request, "anime/genre_detail.html", context)

def delete_studio(request, pk):
    studio = Studio.objects.get(pk=pk)
    studio.delete()
    return redirect("anime:studio_list")

def update_studio(request, pk):
    studio = Studio.objects.get(pk=pk)
    
    if request.method == "GET":
        form = StudioForm(instance=studio)
        return render(request, "anime/create_studio.html", {"form" : form})

    if request.method == "POST":
        form = StudioForm(request.POST, instance=studio)
        
        if form.is_valid():
            form.save()
            return redirect("anime:studio_list")

def studio_detail(request, pk):
    studio = Studio.objects.get(pk=pk)
    context = {"studio": studio}
    return render(request, "anime/studio_detail.html", context)


