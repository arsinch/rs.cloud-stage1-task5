from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    """Главная страница"""
    return render(request, 'main/home.html', {
        'title': 'Главная страница',
        'message': 'Добро пожаловать в Django проект!'
    })

def about(request):
    """Страница о проекте"""
    return render(request, 'main/about.html', {
        'title': 'О проекте',
        'message': 'Это базовый Django проект'
    })
