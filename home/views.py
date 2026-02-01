from django.shortcuts import render

# Create your views here.
def index(requet):
    return render(requet, 'home/index.html')

def contacto(request):
    return render(request, 'home/contacto.html')

def noticias(request):
    return render(request, 'home/noticias.html')