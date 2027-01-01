
from django.shortcuts import render, get_object_or_404
from accounts.views import role_required
from internships.models import Vacancy
from companies.models import Company

# view for coordinator dashboard
@role_required('COORDINATOR')
def dashboard(request):
    return render(request, 'coordinator/dashboard.html')

# view vacancy list with filters for approval status and company
@role_required('COORDINATOR')
def vacancy_list(request):

    vacancies = Vacancy.objects.select_related(
        'company', 'coordinator'
    ).order_by('-submitted_at', '-vacancy_id')

    companies = Company.objects.all().order_by('company_name')

    # Retrieve selected filters
    selected_status = request.GET.get('status', '')
    selected_company = request.GET.get('company', '')

    # Filter by approval status
    if selected_status in dict(Vacancy.APPROVAL_STATUS_CHOICES):
        vacancies = vacancies.filter(
            approval_status=selected_status
        )

    # Filter by company
    if selected_company.isdigit():
        vacancies = vacancies.filter(
            company_id=selected_company
        )

    context = {
        'vacancies': vacancies,
        'companies': companies,
        'status_choices': Vacancy.APPROVAL_STATUS_CHOICES,
        'selected_status': selected_status,
        'selected_company': selected_company,

        'pending_count': Vacancy.objects.filter(
            approval_status='Pending'
        ).count(),

        'approved_count': Vacancy.objects.filter(
            approval_status='Approved'
        ).count(),

        'rejected_count': Vacancy.objects.filter(
            approval_status='Rejected'
        ).count(),
    }

    return render(
        request,
        'coordinator/vacancies/vacancy_list.html',
        context
    )

# view for vacancy detail
@role_required('COORDINATOR')
def vacancy_detail(request, vacancy_id):

    vacancy = get_object_or_404(
        Vacancy.objects.select_related(
            'company', 'coordinator__user'
        ).prefetch_related(
            'vacancy_skills__skill'
        ),
        vacancy_id=vacancy_id
    )

    context = {
        'vacancy': vacancy,
    }

    return render(
        request,
        'coordinator/vacancies/vacancy_detail.html',
        context
    )
