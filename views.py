from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import Event, Registration

def register(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('login')
    return render(request, 'register.html', {'form': form})

def event_list(request):
    events = Event.objects.all().order_by('date')
    return render(request, 'event_list.html', {'events': events})

def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk)
    return render(request, 'event_detail.html', {'event': event})

@login_required
def create_event(request):
    if request.method == 'POST':
        Event.objects.create(
            title=request.POST['title'],
            description=request.POST['description'],
            venue=request.POST['venue'],
            date=request.POST['date'],
            time=request.POST['time'],
            organizer=request.user,
        )
        return redirect('event_list')
    return render(request, 'create_event.html')

@login_required
def register_event(request, pk):
    event = get_object_or_404(Event, pk=pk)
    Registration.objects.get_or_create(user=request.user, event=event)
    return redirect('event_detail', pk=pk)

@login_required
def delete_event(request, pk):
    event = get_object_or_404(Event, pk=pk, organizer=request.user)
    event.delete()
    return redirect('event_list')
