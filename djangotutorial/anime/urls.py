from django.urls import path
from . import views

app_name = "anime"
urlpatterns = [
    path("genre/", views.create_genre, name="create_genre"),
    path("genre/list", views.genre_list, name="genre_list") 
]
