from django.conf import settings
from django.db import models

# Create your models here.
class Student(models.Model):
    student_id = models.AutoField(primary_key=True)

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='student'
    )

    programme = models.ForeignKey(
        'common.Programme',
        on_delete=models.PROTECT,
        related_name='students'
    )

    phone = models.CharField(max_length=20)
    preferred_location = models.CharField(max_length=100)

    def __str__(self):
       return self.user.get_full_name() or self.user.username

class StudentSkill(models.Model):

    SOURCE_CHOICES = [
        ('MANUAL', 'Manual Entry'),
        ('RESUME', 'Resume Analysis'),
    ]

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='student_skills'
    )

    skill = models.ForeignKey(
        'common.Skill',
        on_delete=models.PROTECT,
        related_name='student_skills'
    )

    source = models.CharField(
        max_length=20,
        choices=SOURCE_CHOICES,
        default='MANUAL'
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'skill'],
                name='unique_student_skill'
            )
        ]

    def __str__(self):
        return f"{self.student} - {self.skill}"

class Resume(models.Model):
    resume_id = models.AutoField(primary_key=True)

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='resumes'
    )

    file_name = models.CharField(max_length=255)

    file_path = models.FileField(
        upload_to='resumes/',
        max_length=500
    )

    file_type = models.CharField(max_length=20)
    file_size = models.PositiveBigIntegerField()
    uploaded_at = models.DateTimeField(auto_now_add=True)
    is_current = models.BooleanField(default=True)

    def __str__(self):
        return self.file_name

class ResumeKeyword(models.Model):
    keyword_id = models.AutoField(primary_key=True)

    resume = models.ForeignKey(
        Resume,
        on_delete=models.CASCADE,
        related_name='keywords'
    )

    keyword = models.CharField(max_length=100)

    is_approved = models.BooleanField(default=False)

    def __str__(self):
        return self.keyword