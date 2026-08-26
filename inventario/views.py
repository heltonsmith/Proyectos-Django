from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
import json

# Create your views here.
def fun_home(request):
    return HttpResponse("<div>"
    "<h1>Bienvenido a la página de inicio</h1>"
    "</div>")

def fun_saludo(request):
    return HttpResponse("Hola")

def fun_items(request):
    with open('data/items.json') as f:
        items = json.load(f)
    return JsonResponse(items, safe=False)