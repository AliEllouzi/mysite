from django.shortcuts import render
from .models import Livre

def accueil(request):
    livres = Livre.objects.select_related('categorie').all()
    context = {
        "titre": "Accueil",
        "livres": livres,
    }
    return render(request, 'catalogue/accueil.html', context)
