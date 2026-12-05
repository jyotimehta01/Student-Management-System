from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Course
from .forms import CourseForm


def course_list(request):
    search = request.GET.get('search', '')

    courses = Course.objects.select_related('teacher').all()

    if search:
        courses = courses.filter(
            Q(course_code__icontains=search) |
            Q(course_name__icontains=search) |
            Q(duration__icontains=search) |
            Q(teacher__full_name__icontains=search)
        )

    paginator = Paginator(courses, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    context = {
        'page_obj': page_obj,
        'search': search,
        'total_courses': courses.count(),
    }

    return render(request, 'courses/course_list.html', context)


def course_add(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Course added successfully!')
            return redirect('courses:course_list')
    else:
        form = CourseForm()

    return render(request, 'courses/course_form.html', {
        'form': form,
        'title': 'Add Course',
    })


def course_detail(request, pk):
    course = get_object_or_404(
        Course.objects.select_related('teacher'),
        pk=pk
    )

    return render(request, 'courses/course_detail.html', {
        'course': course,
    })


def course_edit(request, pk):
    course = get_object_or_404(Course, pk=pk)

    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)

        if form.is_valid():
            form.save()
            messages.success(request, 'Course updated successfully!')
            return redirect('courses:course_list')
    else:
        form = CourseForm(instance=course)

    return render(request, 'courses/course_form.html', {
        'form': form,
        'title': 'Edit Course',
        'course': course,
    })


def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)

    if request.method == 'POST':
        course.delete()
        messages.success(request, 'Course deleted successfully!')
        return redirect('courses:course_list')

    return render(request, 'courses/course_confirm_delete.html', {
        'course': course,
    })