
from django.urls import path
from . import views

app_name = 'coordinator'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),

    path(
        'vacancies/',
        views.vacancy_list,
        name='vacancy_list'
    ),

    path(
        'vacancies/<int:vacancy_id>/',
        views.vacancy_detail,
        name='vacancy_detail'
    ),
]
