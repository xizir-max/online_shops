from django.shortcuts import render, redirect
from django.contrib import messages
from .models import *

def submit_client(request):
    """Сохранение данных из форм Contact и Subscribe в модель Client."""
    if request.method == 'POST':
        form_type = request.POST.get('form_type', 'contact')
        
        if form_type == 'contact':
            name = request.POST.get('name', '').strip()
            email = request.POST.get('email', '').strip()
            number = request.POST.get('number', '').strip()
            text = request.POST.get('text', '').strip()
            if email:
                Client.objects.create(name=name, email=email, number=number, text=text)
                messages.success(request, 'Сообщение отправлено!')
            else:
                messages.error(request, 'Укажите email.')
        elif form_type == 'subscribe':
            email = request.POST.get('email', '').strip()
            if email:
                Client.objects.create(email=email, text='Подписка на рассылку')
                messages.success(request, 'Вы подписаны на рассылку!')
            else:
                messages.error(request, 'Укажите email.')
        
        referer = request.META.get('HTTP_REFERER', '/')
        return redirect(referer)
    
    return redirect('index')

def index(request):
    template = 'mainapp/index.html'
    context = {}
    return render(request, template, context)

def about(request):
    templates = 'mainapp/about.html'
    context = {}
    return render(request, templates, context)


def shop(request):
    templates = 'mainapp/shop.html'
    categories = Category.objects.all()
    context = {
        'categories': categories,
        'product' : Product.objects.all()
    }
    return render(request, templates, context)


def contact(request):
    templates = 'mainapp/contact.html'
    context = {}
    return render(request, templates, context)