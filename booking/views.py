from django.shortcuts import render
from booking.models import Apartment

# Create your views here.
def home(request):
    apartments = Apartment.objects.all()
    return render(request, 'home.html', {'apartments': apartments})