from django.conf import settings
from django.db import models


class Company(models.Model):
    company_id = models.AutoField(primary_key=True)

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='company'
    )

    company_name = models.CharField(max_length=255)
    industry = models.CharField(max_length=100)
    contact_email = models.EmailField(max_length=254)
    contact_number = models.CharField(max_length=20)
    company_address = models.TextField()
    company_description = models.TextField()

    def __str__(self):
        return self.company_name