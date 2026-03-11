from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("games", views.games, name="games"),
    path("services", views.services, name="services"),
    path("gallery", views.gallery, name="gallery"),
    path("about", views.about, name="about"),
    path("register", views.register, name="register"),
    path("login", views.login, name="login"),
    path("logout", views.logout, name="logout"),
    path("booking", views.booking, name="booking"),
    path("cancel", views.cancel, name="cancel"),
    path("login_games", views.login_games, name="login_games"),
    path("login_cancel", views.login_cancel, name="login_cancel"),
]