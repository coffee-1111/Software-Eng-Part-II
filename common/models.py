from django.db import models

class Programme(models.Model):
    programme_id = models.AutoField(primary_key=True)
    programme_code = models.CharField(max_length=20, unique=True)
    programme_name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.programme_code} - {self.programme_name}"

class Skill(models.Model):
    skill_id = models.AutoField(primary_key=True)
    skill_name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)

    def __str__(self):
        return self.skill_name