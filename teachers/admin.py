from django.contrib import admin
from .models import Teacher


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = (
        'employee_id',
        'full_name',
        'email',
        'phone',
        'specialization',
        'joining_date',
    )

    search_fields = (
        'employee_id',
        'full_name',
        'email',
    )

    list_filter = (
        'gender',
        'specialization',
    )
