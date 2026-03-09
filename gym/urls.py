from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('trainers/', views.trainers, name='trainers'),
    path('classes/', views.classes, name='classes'),
    path('membership/', views.membership, name='membership'),
    path('contact/', views.contact, name='contact'),
    path('signup/', views.signup, name='signup'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('success/', views.success, name='success'),
    path('registrations/',views.registration_list,name='registration_list'),

    path('edit/<int:id>/',views.edit_registration,name='edit_registration'),
    path('delete/<int:id>/',views.delete_registration,name='delete_registration'),
    path('registrations/', views.registration_list, name='registration_list'),
    path('logout/', views.logout_view, name='logout')

]