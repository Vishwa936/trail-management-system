from django.shortcuts import render

# Create your views here.
def landing_page(request):
    return render(request, 'app/index.html')
def add_trail(request):
    return render(request, 'app/addTrail.html')
def user_login(request):
    return render(request, 'app/userLogin.html')
def user_register(request):
    return render(request, 'app/userRegistration.html')
def user_profile(request):
    return render(request,'app/userProfile.html')
def user_management(request):
    return render(request,'app/userManagement.html')