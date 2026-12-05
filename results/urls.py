from django.urls import path
from . import views

app_name = 'results'

urlpatterns = [
    path('', views.result_list, name='result_list'),
    path('add/', views.result_add, name='result_add'),
    path('<int:pk>/', views.result_detail, name='result_detail'),
    path('<int:pk>/edit/', views.result_edit, name='result_edit'),
    path('<int:pk>/delete/', views.result_delete, name='result_delete'),
]