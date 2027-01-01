from django.http import HttpResponseForbidden
from django.shortcuts import render, redirect
from django.db import transaction
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.views.decorators.http import require_POST
from functools import wraps

from .forms import StudentRegistrationForm
from .models import UserProfile

#registration
def register(request):
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)

        if form.is_valid():
            with transaction.atomic():
                user = form.save()

                # Defaults to STUDENT in production
                role = form.cleaned_data.get('role', 'STUDENT')

                UserProfile.objects.create(
                    user=user,
                    role=role
                )

            return redirect('login')

    else:
        form = StudentRegistrationForm()

    return render(request, 'register.html', {'form': form})

# login
def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')

        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'login.html')

# Logout
@login_required
@require_POST
def user_logout(request):
    logout(request)
    return redirect('login')

# gets the account role
@login_required
def home(request):
    try:
        role = request.user.profile.role

    except UserProfile.DoesNotExist:
        if request.user.is_superuser:
            role = 'ADMIN'
        else:
            return HttpResponseForbidden(
                'No user profile has been assigned.'
            )

    dashboards = {
    'STUDENT': 'student_home',
    'COMPANY': 'company_home',
    'COORDINATOR': 'coordinator:dashboard',
    'ADMIN': 'admin_home',
    }

    dashboard = dashboards.get(role)

    if dashboard is None:
        return HttpResponseForbidden('Invalid user role.')

    return redirect(dashboard)

# role-based access control
def role_required(required_role):
    def decorator(view_func):
        @wraps(view_func)
        @login_required
        def wrapper(request, *args, **kwargs):

            try:
                role = request.user.profile.role

            except UserProfile.DoesNotExist:
                role = 'ADMIN' if request.user.is_superuser else None

            if role != required_role:
                return HttpResponseForbidden(
                    'You do not have permission to access this page.'
                )

            return view_func(request, *args, **kwargs)

        return wrapper

    return decorator
