from django.shortcuts import render, redirect, HttpResponse, get_object_or_404
from .models import Reservation, Table
from .forms import TableForm, ReservationForm
from datetime import datetime, timedelta
from django.contrib.auth.decorators import login_required
# Create your views here.

@login_required(login_url="/login")

def mainView(request):
    page = int(request.GET.get('page', 0)) 
    currentDate = datetime.now().date()
    daysToMonday = currentDate.weekday()  # Monday is 0, Sunday is 6
    startDate = currentDate - timedelta(days=daysToMonday) + timedelta(days=page*7)
    days = [((startDate + timedelta(days=i)).strftime("%d-%m-%Y"), (startDate + timedelta(days=i)).strftime("%A"))
        for i in range(7)]

    reservations = Reservation.objects.all().order_by('start_hour')

    for reservation in reservations:
        reservation.date = reservation.date.strftime("%d-%m-%Y")

    tables = Table.objects.all()

    context = {'reservations': reservations, 'tables': tables, 'dates': days, 'page': page + 1, 'pageprev': page -1}
    
    return render(request,'mainView.html', context)


def addTable(request):
    if request.user.username != 'Admin':
        return redirect('/reservation')
    if request.method == 'POST':
        form = TableForm(request.POST)  # Include request.FILES to handle file uploads
        if form.is_valid():
            form.save()
            return redirect('mainView')  # Redirect to some view after saving
    else:
        form = TableForm()
    return render(request, 'addTable.html', {'form': form})


def addReservation(request, id = 1):
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('mainView')  # Redirect to some view after saving
    else:
        table = get_object_or_404(Table, id=id)
        form = ReservationForm(initial={'table': table})
    return render(request, 'addReservation.html', {'form': form, 'id': id})


def editReservation(request, id):
    reservation = get_object_or_404(Reservation, id=id)
    if request.method == 'POST':
        form = ReservationForm(request.POST, request.FILES, instance=reservation)
        if form.is_valid():
            form = form.save(commit=False)
            form.save()
            return redirect('/reservation/')  # Redirect to news list or detail page after saving
    else:
        form = ReservationForm(instance=reservation)  # Populate the form with the current data
    context = {'form': form, 'id': id}
    return render(request, 'editReservation.html', context)


def deleteReservation(request, id):
    reservation = get_object_or_404(Reservation, id = id)
    reservation.delete()
    return redirect('/reservation/')


def editTable(request, id):
    if request.user.username != 'Admin':
        return redirect('/reservation')
    table = get_object_or_404(Table, id=id)
    if request.method == 'POST':
        form = TableForm(request.POST, instance=table)
        if form.is_valid():
            form = form.save(commit=False)
            form.save()
            return redirect('/reservation/')  # Redirect to news list or detail page after saving
    else:
        form = TableForm(instance=table)  # Populate the form with the current data
    context = {'form': form, 'id': id}
    return render(request, 'editTable.html', context)


def deleteTable(request, id):
    if request.user.username != 'Admin':
        return redirect('/reservation')
    table = get_object_or_404(Table, id = id)
    table.delete()
    return redirect('/reservation/')