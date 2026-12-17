from django.urls import path

from . import views

# templates url = href="{% url '<app_name>:<url_name>' %}"

app_name = "anime"
urlpatterns = [
    path("genre/", views.create_genre, name="create_genre"),
    path("genre/list", views.genre_list, name="genre_list"),
]
