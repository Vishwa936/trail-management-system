from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing_page, name='landing_page'),
    path('index/', views.landing_page, name='landing_page'),
    path('add-trail/', views.add_trail, name='add_trail'),
    path('login/', views.user_login, name='login'),
    path('register/', views.user_register, name='register'),
    path('profile/', views.user_profile, name='user_profile'),
    path('user-management', views.user_management, name='user_management'),
    path('search/', views.search_trail, name='search_trail'),
    path('trail/<int:trail_id>/', views.trail_detail, name='trail_detail'),
    path('submit-trail/', views.submit_trail, name='submit_trail'),
    path('logout/', views.user_logout, name='logout'),    
    path('trail/<int:trail_id>/review/', views.add_review, name='add_review'),
    path('admin-landing/', views.admin_landing, name='admin_landing'),
    path('trail/<int:trail_id>/approve/', views.approve_trail, name='approve_trail'),
    path('trail/<int:trail_id>/reject/', views.reject_trail, name='reject_trail'),
    # path('trail/<int:trail_id>/edit/', views.edit_trail, name='edit_trail'),
    path('trail/<int:trail_id>/delete/', views.delete_trail, name='delete_trail'),


]