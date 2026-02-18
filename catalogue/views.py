from django.shortcuts import render
def accueil(request):
 context = {
 "titre": "Accueil"
 }
 return render(request, 'catalogue/accueil.html', context) 