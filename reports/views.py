from django.shortcuts import render

from students.models import Student
from teachers.models import Teacher
from courses.models import Course
from attendance.models import Attendance
from results.models import Result


def report_dashboard(request):

    total_students = Student.objects.count()
    total_teachers = Teacher.objects.count()
    total_courses = Course.objects.count()

    total_attendance = Attendance.objects.count()

    present_count = Attendance.objects.filter(
        status='Present'
    ).count()

    absent_count = Attendance.objects.filter(
        status='Absent'
    ).count()

    leave_count = Attendance.objects.filter(
        status='Leave'
    ).count()

    total_results = Result.objects.count()

    pass_count = sum(
        1 for result in Result.objects.all()
        if result.percentage >= 33
    )

    fail_count = total_results - pass_count

    context = {
        'total_students': total_students,
        'total_teachers': total_teachers,
        'total_courses': total_courses,

        'total_attendance': total_attendance,
        'present_count': present_count,
        'absent_count': absent_count,
        'leave_count': leave_count,

        'total_results': total_results,
        'pass_count': pass_count,
        'fail_count': fail_count,
    }

    return render(request, 'reports/report_dashboard.html', context)