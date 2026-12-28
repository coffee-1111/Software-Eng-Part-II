from django.shortcuts import render, redirect
from django.db import transaction
from .forms import StudentRegistrationForm
from .models import UserProfile
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages

def register(request):

    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)

        if form.is_valid():
            # with transaction.atomic():
                user = form.save()

                # automatically gives new accounts student role
                # UserProfile.objects.create(
                #     user=user,
                #     role='STUDENT'
                # )

        return redirect('login')

    else:
        form = StudentRegistrationForm()

    return render(
        request,
        'register.html',
        {'form': form}
    )

# gets the account role
@login_required
def home(request):

    # Get the currently logged-in user's profile
    try:
        role = request.user.profile.role
    except UserProfile.DoesNotExist:
        # Allow Django superusers without a UserProfile
        if request.user.is_superuser:
            role = 'ADMIN'
        else:
            return redirect('login')

    # Select the appropriate dashboard
    dashboards = {
        'STUDENT': 'dashboards/student_home.html',
        'COMPANY': 'dashboards/company_home.html',
        'COORDINATOR': 'dashboards/coordinator_home.html',
        'ADMIN': 'dashboards/admin_home.html',
    }

    template = dashboards.get(role)

    if template is None:
        return redirect('login')

    return render(request, template)

#registration
def register(request):
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)

        if form.is_valid():
            with transaction.atomic():
                user = form.save()

                UserProfile.objects.create(
                    user=user,
                    role='STUDENT'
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


