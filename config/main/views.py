from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator

from .models import Teacher
from .forms import RegisterForm

def home(request):
    lang = request.GET.get('lang', 'uz')  # Default to Uzbek
    teacher_list = Teacher.objects.filter(language=lang).order_by('-id')
    return render(request, 'teachers.html', {
        'teachers': teacher_list,
        'current_lang': lang
    })

def teachers(request):
    lang = request.GET.get('lang', 'uz')  # Default to Uzbek
    teacher_list = Teacher.objects.filter(language=lang)
    return render(request, 'teachers.html', {
        'teachers': teacher_list,
        'current_lang': lang
    })


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'royhattan otdiz! Endi login qiling.')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, f'Xush kelibsiz, {username}!')
            return redirect('home')
        messages.error(request, 'Login yoki parol xato!')
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    messages.info(request, 'tizimda chiqding.')
    return redirect('login')