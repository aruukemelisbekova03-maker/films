
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from .models import Film
from .forms import RegisterForm, FilmForm
from django.contrib.auth.forms import AuthenticationForm

def home(request):
    return render(request, "movies/home.html")

def about(request):
    return render(request, "movies/about.html")

def genres(request):
    films = Film.objects.all()
    return render(request, "movies/genres.html", {"films": films})

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.save()
            login(request, user)
            return redirect("add_film")
    else:
        form = RegisterForm()
    return render(request, "movies/register.html", {"form": form})
def user_login(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("genres")
    else:
        form = AuthenticationForm()
    return render(request, "movies/login.html", {"form": form})

def user_logout(request):
    logout(request)
    return redirect("home")


from django.contrib.auth.decorators import login_required

# @login_required
# def add_film(request):
#     if request.method == "POST":
#         title = request.POST.get("title")
#         genre = request.POST.get("genre")
#         year = request.POST.get("year")
#         director = request.POST.get("director")
#         rating = request.POST.get("rating")
#         opinion = request.POST.get("opinion")
#
#
#         print(f"Добавлен фильм: {title}, жанр {genre}")
#
#         return redirect("home")
#
#     return render(request, "add_film.html")

def add_film(request):
    if request.method == "POST":
        form = FilmForm(request.POST)
        if form.is_valid():
            film = form.save(commit=False)
            film.added_by = request.user
            film.save()
            return redirect("genres")
    else:
        form = FilmForm()
    return render(request, "movies/add_film.html", {"form": form})
