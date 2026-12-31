from django.db import models


class Vacancy(models.Model):

    vacancy_id = models.AutoField(primary_key=True)

    company = models.ForeignKey(
        'companies.Company',
        on_delete=models.CASCADE,
        related_name='vacancies'
    )

    coordinator = models.ForeignKey(
        'coordinator.Coordinator',
        on_delete=models.PROTECT,
        related_name='vacancies',
        null=True,
        blank=True
    )

    position_title = models.CharField(max_length=255)
    job_description = models.TextField()
    required_qualifications = models.TextField()
    internship_duration = models.CharField(max_length=100)
    available_slots = models.PositiveIntegerField()
    location = models.CharField(max_length=255)
    application_deadline = models.DateField()

    APPROVAL_STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    approval_status = models.CharField(
        max_length=20,
        choices=APPROVAL_STATUS_CHOICES,
        default='Pending'
    )

    rejection_reason = models.TextField(
        blank=True
    )

    submitted_at = models.DateTimeField(
        null=True,
        blank=True
    )

    reviewed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.position_title


class VacancySkill(models.Model):

    pk = models.CompositePrimaryKey(
        'vacancy_id',
        'skill_id'
    )

    vacancy = models.ForeignKey(
        Vacancy,
        on_delete=models.CASCADE,
        related_name='vacancy_skills'
    )

    skill = models.ForeignKey(
        'common.Skill',
        on_delete=models.CASCADE,
        related_name='vacancy_skills'
    )

    def __str__(self):
        return f"{self.vacancy} - {self.skill}"