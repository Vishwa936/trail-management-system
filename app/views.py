from django.shortcuts import render

# Create your views here.
def landing_page(request):
    return render(request, 'app/index.html')
def add_trail(request):
    return render(request, 'app/addTrail.html')
