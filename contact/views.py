
from django.shortcuts import render, redirect
from .models import Contact

def home(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        contact = request.POST.get('contact')
        address = request.POST.get('address')

        Contact.objects.create(
            name=name,
            email=email,
            contact=contact,
            address=address
        )

        return render(request, 'home.html', {
            'success': True
        })

    return render(request, 'home.html')

# Create your views here.
