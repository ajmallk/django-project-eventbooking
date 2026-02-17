from django.shortcuts import render ,redirect
from .models import Event
from .forms import BookingForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required


def index(request):
    return render(request, 'index.html')


def about(request):
    return render(request, 'about.html')


@login_required(login_url='login')
def events(request):
    context = {
        'eve': Event.objects.all()
    }
    return render(request, 'events.html', context)


@login_required(login_url='login')
def booking_view(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Booking successful! We will contact you shortly.')
            return redirect('/')
    
    # If using specific events, we might want to prepopulate logic here, but keeping simple for now
    form = BookingForm()
    context = {
        'form': form
    }
    return render(request, 'booking.html', context)


@login_required(login_url='login')
def contact(request):
    return render(request, 'contact.html')
