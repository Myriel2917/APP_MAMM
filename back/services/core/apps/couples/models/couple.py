import uuid
from django.db import models

class Couple(models.Model):
    class Status(models.TextChoices):
        ACTIVE = 'active', 'Active'
        PENDING = 'pending', 'Pending'
        DISSOLVED = 'dissolved', 'Dissolved'
        
    id = models.UUIDField(default=uuid.uuid4, primary_key=True, editable=False)
    is_active = models.BooleanField(default=True)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.ACTIVE)
    created_at = models.DateTimeField(auto_now_add=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    aniversary_date = models.DateField(null=False, blank=True)
    cover_key = models.CharField(max_length=255, null=True, blank=True)
    dissolved_at = models.DateTimeField(null=True, blank=True)
    purge_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        db_table = 'couples'
        verbose_name = 'Pareja'
        indexes = [models.Index(fields=['status']), models.Index(fields=['purge_at'])]
        constraints = [
            models.CheckConstraint(
                condition=~models.Q(status="dissolved") | models.Q(dissolved_at__isnull=False, is_active=False),
                name="pareja_disuelta_coherente"
            ),
        ]
    