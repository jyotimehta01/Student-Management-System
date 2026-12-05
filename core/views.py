from django.shortcuts import render

from students.models import Student
from teachers.models import Teacher
from courses.models import Course
from attendance.models import Attendance
from results.models import Result


def dashboard(request):

    context = {
        'total_students': Student.objects.count(),
        'total_teachers': Teacher.objects.count(),
        'total_courses': Course.objects.count(),
        'total_attendance': Attendance.objects.count(),
        'total_results': Result.objects.count(),
    }

    return render(request, 'dashboard.html', context)