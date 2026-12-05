from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        'admission_number',
        'full_name',
        'gender',
        'email',
        'phone',
        'admission_date',
    )

    search_fields = (
        'full_name',
        'admission_number',
        'email',
    )

    list_filter = ('gender', 'admission_date')