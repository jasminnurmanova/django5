from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def age(request,yosh):
    if yosh>=18:
        return HttpResponse("Voyaga yetgan")
    else:
        return HttpResponse("Voyaga yetmagan")
