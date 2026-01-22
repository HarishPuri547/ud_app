from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_udhaar, name='add_udhaar'),
    path('list/', views.udhaar_list, name='udhaar_list'),
    path('edit/<int:id>/', views.edit_udhaar, name='edit_udhaar'),
    path('delete/<int:id>/', views.delete_udhaar, name='delete_udhaar'),

]
