from django.db import models
from django.contrib.auth.models import User

class Coordinator(models.Model):

    coordinator_id = models.CharField(
        primary_key=True,
        max_length=5,
        editable=False
    )

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='coordinator'
    )

    department = models.CharField(max_length=100)

    phone_number = models.CharField(max_length=20)

    def save(self, *args, **kwargs):
        if not self.coordinator_id:
            existing_ids = Coordinator.objects.values_list(
                'coordinator_id', flat=True
            )

            numbers = [
                int(coordinator_id[1:])
                for coordinator_id in existing_ids
                if coordinator_id.startswith('I')
                and coordinator_id[1:].isdigit()
            ]

            next_number = max(numbers, default=0) + 1
            self.coordinator_id = f'I{next_number:02d}'

        super().save(*args, **kwargs)

    def __str__(self):
        return self.coordinator_id

# class Placement(models.Model):
#     placement_id = models.AutoField(primary_key=True)

#     application = models.OneToOneField(
#         'internships.Application',
#         on_delete=models.CASCADE,
#         related_name='placement'
#     )

#     coordinator = models.ForeignKey(
#         Coordinator,
#         on_delete=models.PROTECT,
#         related_name='placements'
#     )

#     start_date = models.DateField()
#     end_date = models.DateField()
#     actual_start_date = models.DateField(null=True, blank=True)

#     status = models.CharField(max_length=30)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return str(self.placement_id)