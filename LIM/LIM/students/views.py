from django.shortcuts import render


def home(request):
    return render(request, 'students/index.html')


def contact(request):
    return render(request, 'students/contact.html')
    