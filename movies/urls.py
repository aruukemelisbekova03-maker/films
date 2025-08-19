from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("genres/", views.genres, name="genres"),
    path("register/", views.register, name="register"),
    path("login/", views.user_login, name="login"),
    path("logout/", views.user_logout, name="logout"),
    path("about/", views.about, name="about"),
    path('add_film/', views.add_film, name="add_film")
]