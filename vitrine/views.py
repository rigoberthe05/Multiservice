from django.shortcuts import render

def accueil(request):
    return render(request, 'vitrine/accueil.html')