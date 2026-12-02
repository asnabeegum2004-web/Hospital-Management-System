from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('doctors/', views.doctor_list, name='doctor_list'),
    path('booking/', views.booking, name='booking'),
    path('contact/', views.contact, name='contact'),

    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/doctors/', views.admin_doctor, name='admin_doctor'),
    path('dashboard/add-doctor/', views.add_doctor, name='add_doctor'),
    path('dashboard/edit-doctor/<int:id>/', views.edit_doctor, name='edit_doctor'),
    path('dashboard/delete-doctor/<int:id>/', views.delete_doctor, name='delete_doctor'),
    path('dashboard/patients/', views.patient_list, name='patient_list'),
    path('dashboard/messages/', views.message_list, name='message_list'),

]