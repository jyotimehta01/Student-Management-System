from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Attendance


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):

    list_display = (
        'student',
        'date',
        'status',
        'remarks',
    )

    search_fields = (
        'student__full_name',
        'student__admission_number',
    )

    list_filter = (
        'date',
        'status',
    )

    date_hierarchy = 'date'