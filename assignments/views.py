from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Assignment


def assignment_list(request):
    assignments = Assignment.objects.select_related('course').all()

    search = request.GET.get('search', '')
    if search:
        assignments = assignments.filter(title__icontains=search)

    return render(request, 'assignments/assignment_list.html', {
        'assignments': assignments,
        'search': search,
    })


def assignment_add(request):
    from .forms import AssignmentForm

    if request.method == 'POST':
        form = AssignmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Assignment added successfully.')
            return redirect('assignments:assignment_list')
    else:
        form = AssignmentForm()

    return render(request, 'assignments/assignment_form.html', {
        'form': form,
        'title': 'Add Assignment',
    })


def assignment_edit(request, pk):
    from .forms import AssignmentForm

    assignment = get_object_or_404(Assignment, pk=pk)

    if request.method == 'POST':
        form = AssignmentForm(request.POST, instance=assignment)
        if form.is_valid():
            form.save()
            messages.success(request, 'Assignment updated successfully.')
            return redirect('assignments:assignment_list')
    else:
        form = AssignmentForm(instance=assignment)

    return render(request, 'assignments/assignment_form.html', {
        'form': form,
        'title': 'Edit Assignment',
    })


def assignment_delete(request, pk):
    assignment = get_object_or_404(Assignment, pk=pk)

    if request.method == 'POST':
        assignment.delete()
        messages.success(request, 'Assignment deleted successfully.')
        return redirect('assignments:assignment_list')

    return render(request, 'assignments/assignment_confirm_delete.html', {
        'assignment': assignment,
    })

def assignment_detail(request, pk):
    assignment = get_object_or_404(Assignment, pk=pk)

    return render(request, 'assignments/assignment_detail.html', {
        'assignment': assignment,
    })