from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Attendance
from .forms import AttendanceForm


def attendance_list(request):
    search = request.GET.get('search', '')
    date = request.GET.get('date', '')
    status = request.GET.get('status', '')

    attendance = Attendance.objects.select_related('student').all()

    if search:
        attendance = attendance.filter(
            Q(student__full_name__icontains=search) |
            Q(student__admission_number__icontains=search)
        )

    if date:
        attendance = attendance.filter(date=date)

    if status:
        attendance = attendance.filter(status=status)

    paginator = Paginator(attendance, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'attendance/attendance_list.html', {
        'page_obj': page_obj,
        'search': search,
        'selected_date': date,
        'selected_status': status,
    })


def attendance_add(request):
    if request.method == 'POST':
        form = AttendanceForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Attendance marked successfully!')
            return redirect('attendance:attendance_list')
    else:
        form = AttendanceForm()

    return render(request, 'attendance/attendance_form.html', {
        'form': form,
        'title': 'Mark Attendance',
    })


def attendance_edit(request, pk):
    record = get_object_or_404(Attendance, pk=pk)

    if request.method == 'POST':
        form = AttendanceForm(request.POST, instance=record)

        if form.is_valid():
            form.save()
            messages.success(request, 'Attendance updated successfully!')
            return redirect('attendance:attendance_list')
    else:
        form = AttendanceForm(instance=record)

    return render(request, 'attendance/attendance_form.html', {
        'form': form,
        'title': 'Edit Attendance',
    })


def attendance_delete(request, pk):
    record = get_object_or_404(Attendance, pk=pk)

    if request.method == 'POST':
        record.delete()
        messages.success(request, 'Attendance deleted successfully!')
        return redirect('attendance:attendance_list')

    return render(request, 'attendance/attendance_confirm_delete.html', {
        'record': record,
    })