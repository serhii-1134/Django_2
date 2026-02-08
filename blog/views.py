from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
# Create your views here.


def index(request):
    return HttpResponse("Hello World")

def about(request):
    return HttpResponse("Тут Інформація")

def contact(request):
    return HttpResponse("Наші контакти")

def user1(request):
    user={
        "name":"Oleg",
        "age":18,
        "email": "Oleg@gmail.com"
    }
    return JsonResponse(user)