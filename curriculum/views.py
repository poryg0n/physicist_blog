from django.shortcuts import render

def home(request):
    return render(request, "curriculum/templates/home.html")
