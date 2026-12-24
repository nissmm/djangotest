from django.urls import path

from . import views

# templates url = href="{% url '<app_name>:<url_name>' %}"

app_name = "anime"
urlpatterns = [
    path("genre/", views.create_genre, name="genre_create"),
    path("genre/list", views.genre_list, name="genre_list"),
    path("genre/<int:pk>delete", views.delete_genre, name="genre_delete"),
    path("genre/<int:pk>/detail", views.genre_detail, name="genre_detail"),
    path("genre/<int:pk>/update", views.update_genre, name="genre_update"),
    path("anime/", views.create_anime, name="anime_create"),
    path("anime/list", views.anime_list, name="anime_list"),
    # anime/1/delete
    # anime/2/delete
    path("anime/<int:pk>/delete", views.delete_anime, name="anime_delete"),
    path("anime/<int:pk>/detail", views.anime_detail, name="anime_detail"),
    path("anime/<int:pk>/update", views.update_anime, name="anime_update"),
    path("studio/", views.create_studio, name="studio_create"),
    path("studio/list", views.studio_list, name="studio_list"),
    path("studio/<int:pk>/delete", views.delete_studio, name="studio_delete"),
    path("studio/<int:pk>/detail", views.studio_detail, name="studio_detail"),
    path("studio/<int:pk>/update", views.update_studio, name="studio_update"),
]
