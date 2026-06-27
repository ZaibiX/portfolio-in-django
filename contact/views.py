from django.shortcuts import render

# Create your views here.
from .models import ContactInfo

def contact_page(request):
    contact = ContactInfo.objects.first()
    return render(request, 'contact.html', {'contact': contact})