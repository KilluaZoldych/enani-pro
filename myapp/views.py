from django.shortcuts import render
from django.contrib import messages

# Create your views here.

def home(request):
    return render(request, 'myapp/home.html')

def about(request):
    return render(request, 'myapp/about.html')

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        print(f'New message from {name} ({email}): {message}')
        messages.success(request, 'Your message has been received.')
        
    return render(request, 'myapp/contact.html')


def consulting_services(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        print(f'New message from {name} ({email}): {message}')
    return render(request, 'myapp/consulting.html')

def development_services(request):
    return render(request, 'myapp/development.html')

def support_services(request):
    return render(request, 'myapp/support.html')

def services(request):
    return render(request, 'myapp/services.html')
