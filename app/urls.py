from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing_page, name='landing_page'),
    path('index/', views.landing_page, name='landing_page'),
    path('add-trail/', views.add_trail, name='add_trail'),
]