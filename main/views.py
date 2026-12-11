from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return render(request, 'home.html')

def plane(request):
    return render(request, 'plane.html')

def phone(request):
    return render(request, 'phone.html')

def profile(request, username):
    return HttpResponse(f'Bu profil egasi: {username}')

def edit(request, id):
    return HttpResponse(f'Edit profil egasi: {id}')

def test(request):
    context = {
        'name': 'Ali',
        'age': 20,
        'skills': ['python', 'java', 'ruby'],
    }
    return render(request, 'test.html', context)

def about(request):
    context = {
        'name': 'Vali',
        'age': 24,
        'skills': ['Speaking: 8.5', 'Football', 'Run: sec 42km/h'],
    }
    return render(request, 'About.html', context)