from django.http import HttpResponse

def home(request):
    return HttpResponse("  მოგესალმებით!")

from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def films(request):
    films = {
        'Joker': 7.5,
        'La la land': 8.5,
        'Avatar': 7.8,
        'The Mask': 8.6,
        'Pretty woman': 8.6,
    }
    return render(request, 'films.html', {'films': films})
