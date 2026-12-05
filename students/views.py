from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Student
from .forms import StudentForm


def student_list(request):

    students = Student.objects.all()

    search = request.GET.get('search', '')

    if search:
        students = students.filter(
            Q(full_name__icontains=search) |
            Q(admission_number__icontains=search) |
            Q(email__icontains=search) |
            Q(phone__icontains=search)
        )

    paginator = Paginator(students, 10)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    return render(request, 'students/student_list.html', {
        'page_obj': page_obj,
        'search': search,
        'total_students': Student.objects.count(),
    })


def student_add(request):

    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully!')
            return redirect('students:student_list')

    else:
        form = StudentForm()

    return render(request, 'students/student_form.html', {
        'form': form,
        'title': 'Add Student',
    })


def student_detail(request, pk):

    student = get_object_or_404(Student, pk=pk)

    return render(request, 'students/student_detail.html', {
        'student': student,
    })


def student_edit(request, pk):

    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully!')
            return redirect('students:student_list')

    else:
        form = StudentForm(instance=student)

    return render(request, 'students/student_form.html', {
        'form': form,
        'title': 'Edit Student',
    })


def student_delete(request, pk):

    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully!')
        return redirect('students:student_list')

    return render(request, 'students/student_confirm_delete.html', {
        'student': student,
    })