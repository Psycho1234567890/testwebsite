from django.urls import path
from . import views  # Add space after 'from .' for clarity and syntax

urlpatterns = [
    path('', views.index, name='index'),
    path('register/', views.alif, name='register'),
    path('login/', views.login, name='login'),  # 'login' is a built-in function, avoid using it directly
    path('home/', views.home, name='home'),
    path('profile/', views.profile, name='profile'),
    path('editprofile/', views.editprofile, name='editprofile'),
    path('register2/', views.vivo, name='register2'),
    path('login2/', views.login2, name='login2'),
    path('home2/', views.home2, name='home2'),
    path('profile2/', views.profile2, name='profile2'),
    path('editprofile2/', views.editprofile2, name='editprofile2'),

    path('submit_complaint/', views.submit_complaint, name='submit_complaint'),
    path('view_complaints/', views.view_complaints, name='view_complaints'),

    path('complaints/edit/<int:complaint_id>/', views.edit_complaint, name='edit_complaint'),
    path('complaints/delete/<int:complaint_id>/', views.delete_complaint, name='delete_complaint'),
    path('mobile_service/', views.mobile_service, name='mobile_service'),




]
