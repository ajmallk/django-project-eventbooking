from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

def register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        # Password check
        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return render(request, 'reg.html')

        # Username check
        if User.objects.filter(username=name).exists():
            messages.error(request, 'Username already exists')
            return render(request, 'reg.html')

        # Email check
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return render(request, 'reg.html')

        # Create user
        user_reg = User.objects.create_user(
            username=name,
            email=email,
            password=password
        )
        user_reg.save()
        messages.success(request, 'Registration successful. Please login.')
        return redirect('login')

    return render(request, 'reg.html')


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, 'Logged in successfully.')
            
            next_url = request.GET.get('next')
            if next_url:
                return redirect(next_url)
            return redirect('/')
        else:
            messages.error(request, 'Invalid username or password')
            return render(request, 'log.html')

    return render(request, 'log.html')


def user_logout(request):
    logout(request)
    return redirect('/')
