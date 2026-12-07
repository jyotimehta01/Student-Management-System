from django.contrib import admin
from django.urls import path, include
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.dashboard, name='dashboard'),
    path('students/', include('students.urls')),
    path('teachers/', include('teachers.urls')),
    path('courses/', include('courses.urls')),
    path('attendance/', include('attendance.urls')),
    path('results/', include('results.urls')),
    path('reports/', include('reports.urls')),
    path('assignments/', include('assignments.urls')),
    path('calendar/', include('calendar_app.urls')),
]