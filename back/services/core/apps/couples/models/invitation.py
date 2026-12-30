import uuid
from django.db import models
from django.conf import settings
from .couple import Couple

class Invitation(models.Model):
    id = models.UUIDField(default=uuid.uuid4, primary_key=True, editable=False)
    couple = models.ForeignKey(Couple, on_delete=models.CASCADE, related_name="invitations")
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="invitations_sent"
    )
    used_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="invitations_used",
    )
    invited_email = models.EmailField(blank=True)
    code_hash = models.CharField(max_length=128, unique=True)
    expires_at = models.DateTimeField()
    used_at = models.DateTimeField(null=True, blank=True)
    revoked_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        db_table = 'invitations'
        verbose_name = 'Invitacion'
        indexes = [models.Index(fields=['expires_at']), models.Index(fields=['revoked_at'])]
        constraints = [
            models.UniqueConstraint(
                fields=["couple"],
                condition=models.Q(used_at__isnull=True, revoked_at__isnull=True),
                name="invitation_una_vigente",
            ),
            models.CheckConstraint(
                condition = models.Q(used_by__isnull=False, used_at__isnull=False ) | models.Q(used_by__isnull=True, used_at__isnull=True),
                name="invitation_used_consistency"
            )
        ]
    
    def __str__(self):
        return f"Invitation {self.id} for couple {self.couple_id}"
        
