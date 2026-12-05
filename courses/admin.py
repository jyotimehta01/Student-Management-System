from django.contrib import admin
from .models import Course


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = (
        'course_code',
        'course_name',
        'duration',
        'fees',
        'teacher',
    )

    search_fields = (
        'course_code',
        'course_name',
    )

    list_filter = ('duration',)