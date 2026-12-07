from django.urls import path
from . import views

app_name = 'assignments'

urlpatterns = [
    path('', views.assignment_list, name='assignment_list'),
    path('add/', views.assignment_add, name='assignment_add'),
    path('edit/<int:pk>/', views.assignment_edit, name='assignment_edit'),
    path('delete/<int:pk>/', views.assignment_delete, name='assignment_delete'),
    path('<int:pk>/', views.assignment_detail, name='assignment_detail'),
]