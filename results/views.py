from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Result
from .forms import ResultForm


def result_list(request):
    query = request.GET.get('q', '')

    results = Result.objects.select_related(
        'student', 'course'
    ).all()

    if query:
        results = results.filter(
            Q(student__full_name__icontains=query) |
            Q(course__course_name__icontains=query) |
            Q(exam_name__icontains=query)
        )

    paginator = Paginator(results, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'results/result_list.html', {
        'page_obj': page_obj,
        'query': query,
    })


def result_add(request):
    if request.method == 'POST':
        form = ResultForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Result added successfully.')
            return redirect('results:result_list')
    else:
        form = ResultForm()

    return render(request, 'results/result_form.html', {
        'form': form,
        'title': 'Add Result',
    })


def result_detail(request, pk):
    result = get_object_or_404(
        Result.objects.select_related('student', 'course'),
        pk=pk
    )

    return render(request, 'results/result_detail.html', {
        'result': result
    })


def result_edit(request, pk):
    result = get_object_or_404(Result, pk=pk)

    if request.method == 'POST':
        form = ResultForm(request.POST, instance=result)

        if form.is_valid():
            form.save()
            messages.success(request, 'Result updated successfully.')
            return redirect('results:result_list')
    else:
        form = ResultForm(instance=result)

    return render(request, 'results/result_form.html', {
        'form': form,
        'title': 'Edit Result',
    })


def result_delete(request, pk):
    result = get_object_or_404(Result, pk=pk)

    if request.method == 'POST':
        result.delete()
        messages.success(request, 'Result deleted successfully.')
        return redirect('results:result_list')

    return render(request, 'results/result_confirm_delete.html', {
        'result': result
    })