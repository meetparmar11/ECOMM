from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib import messages

from .forms import SignUpForm, LoginForm
from .models import CustomUser


def register(request):
    form = SignUpForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Account created successfully.')
        return redirect('login')
    return render(request, 'registration/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.user_cache
            login(request, user)
            messages.success(request, f'Welcome {user.username}')
            if user.role == CustomUser.Role.SELLER:
                return redirect('/products/add/')
            return redirect('/products/')
    else:
        form = LoginForm()
    return render(request, 'registration/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.success(request, 'Logged out successfully.')
    return redirect('/account/login/')
