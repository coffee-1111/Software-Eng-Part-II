from django.shortcuts import render
from .decorators import coordinator_required


@coordinator_required
def dashboard(request):
    return render(request, 'coordinator/dashboard.html')