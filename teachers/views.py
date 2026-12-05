from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Teacher
from .forms import TeacherForm


def teacher_list(request):
    teachers = Teacher.objects.all()
    search = request.GET.get('search', '')

    if search:
        teachers = teachers.filter(
            Q(full_name__icontains=search) |
            Q(employee_id__icontains=search) |
            Q(email__icontains=search) |
            Q(phone__icontains=search) |
            Q(specialization__icontains=search)
        )

    paginator = Paginator(teachers, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'teachers/teacher_list.html', {
        'page_obj': page_obj,
        'search': search,
        'total_teachers': Teacher.objects.count(),
    })


def teacher_add(request):
    if request.method == 'POST':
        form = TeacherForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Teacher added successfully!')
            return redirect('teachers:teacher_list')
    else:
        form = TeacherForm()

    return render(request, 'teachers/teacher_form.html', {
        'form': form,
        'title': 'Add Teacher',
    })


def teacher_detail(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)

    return render(request, 'teachers/teacher_detail.html', {
        'teacher': teacher,
    })


def teacher_edit(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)

    if request.method == 'POST':
        form = TeacherForm(request.POST, instance=teacher)

        if form.is_valid():
            form.save()
            messages.success(request, 'Teacher updated successfully!')
            return redirect('teachers:teacher_list')
    else:
        form = TeacherForm(instance=teacher)

    return render(request, 'teachers/teacher_form.html', {
        'form': form,
        'title': 'Edit Teacher',
    })


def teacher_delete(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)

    if request.method == 'POST':
        teacher.delete()
        messages.success(request, 'Teacher deleted successfully!')
        return redirect('teachers:teacher_list')

    return render(request, 'teachers/teacher_confirm_delete.html', {
        'teacher': teacher,
    })
