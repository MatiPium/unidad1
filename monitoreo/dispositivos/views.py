from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def inicio(request):
    contexto = {"nombre" : "profe felipe"}
    productos = [
        {"nombre": "sensor 1", "valor": 100},
        {"nombre": "sensor 2", "valor": 100},
        {"nombre": "sensor 3", "valor": 100}
    ]
    
    return render(request, "dispositivos/inicio.html", {"contexto":contexto, "productos": productos})
