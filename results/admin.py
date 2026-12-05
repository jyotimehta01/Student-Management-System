from django.contrib import admin
from .models import Result


@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = (
        'student',
        'course',
        'exam_name',
        'marks_obtained',
        'total_marks',
        'result_date',
    )
    search_fields = (
        'student__full_name',
        'course__course_name',
        'exam_name',
    )
    list_filter = ('course', 'result_date')