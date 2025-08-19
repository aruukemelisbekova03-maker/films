from django import forms
from django.contrib.auth.models import User
from .models import Film

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = User
        fields = ['username', 'email', 'password']

class FilmForm(forms.ModelForm):
    class Meta:
        model = Film
        fields = ['title', 'genre', 'year', 'director', 'rating', 'opinion']