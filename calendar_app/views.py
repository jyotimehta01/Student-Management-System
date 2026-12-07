from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Event
from .forms import EventForm
import calendar
from datetime import date

def event_list(request):
    events = Event.objects.all()

    return render(request, 'calendar_app/event_list.html', {
        'events': events,
    })


def event_add(request):
    form = EventForm(request.POST or None)

    if form.is_valid():
        form.save()
        messages.success(request, 'Event added successfully.')
        return redirect('calendar_app:event_list')

    return render(request, 'calendar_app/event_form.html', {
        'form': form,
        'title': 'Add Event',
    })


def event_edit(request, pk):
    event = get_object_or_404(Event, pk=pk)
    form = EventForm(request.POST or None, instance=event)

    if form.is_valid():
        form.save()
        messages.success(request, 'Event updated successfully.')
        return redirect('calendar_app:event_list')

    return render(request, 'calendar_app/event_form.html', {
        'form': form,
        'title': 'Edit Event',
    })


def event_delete(request, pk):
    event = get_object_or_404(Event, pk=pk)

    if request.method == 'POST':
        event.delete()
        messages.success(request, 'Event deleted successfully.')
        return redirect('calendar_app:event_list')

    return render(request, 'calendar_app/event_confirm_delete.html', {
        'event': event,
    })