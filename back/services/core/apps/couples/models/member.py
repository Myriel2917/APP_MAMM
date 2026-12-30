import uuid
from django.db import models
from django.conf import settings
from .couple import Couple
from django.core.validators import RegexValidator

class Member(models.Model):
    class Slot(models.IntegerChoices):
        SLOT_1 = 1, 'First'
        SLOT_2 = 2, 'Second'
    
    id = models.UUIDField(default=uuid.uuid4, primary_key=True, editable=False)
    couple = models.ForeignKey(Couple, on_delete=models.CASCADE, related_name="members")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="couple_memberships")
    slot = models.PositiveSmallIntegerField(choices=Slot.choices)
    display_name = models.CharField(max_length=80, null=True, blank=True)
    color = models.CharField(max_length=7, null=True, blank=True, validators=[RegexValidator(regex=r'^#[0-9A-Fa-f]{6}$', message='Color must be a valid hex code.')])
    joined_at = models.DateTimeField(auto_now_add=True)
    left_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        db_table = "member"
        verbose_name = "integrante"
        constraints = [
            models.UniqueConstraint(fields=["couple", "user"], condition=models.Q(left_at__isnull=True), name="member_couple_user_uniq"),
            models.UniqueConstraint(
                fields=["couple", "slot"],
                condition=models.Q(left_at__isnull=True),
                name="member_slot_activo_uniq",
            ),
            models.UniqueConstraint(
                fields=["user"],
                condition=models.Q(left_at__isnull=True),
                name="member_una_pareja_activa",
            ),
            models.CheckConstraint(condition=models.Q(slot__in=[1, 2]), name="member_slot_valido"),
        ]

    def __str__(self):
        return self.display_name or self.user.name
