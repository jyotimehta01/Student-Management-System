from django.shortcuts import render
from django.utils import timezone

from students.models import Student
from teachers.models import Teacher
from courses.models import Course
from attendance.models import Attendance
from results.models import Result
from calendar_app.models import Event


def dashboard(request):

    upcoming_events = Event.objects.filter(
        event_date__gte=timezone.localdate()
    ).order_by('event_date')[:5]

    context = {
        'total_students': Student.objects.count(),
        'total_teachers': Teacher.objects.count(),
        'total_courses': Course.objects.count(),
        'total_attendance': Attendance.objects.count(),
        'total_results': Result.objects.count(),
        'upcoming_events': upcoming_events,
    }

    return render(request, 'dashboard.html', context)