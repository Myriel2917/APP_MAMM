import uuid
from decimal import Decimal

from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.core.validators import RegexValidator
from django.db import models


class UserManager(BaseUserManager):
    use_in_migrations = True

    def create_user(self, email, password=None, **extra):
        if not email:
            raise ValueError("El correo es obligatorio")
        user = self.model(email=self.normalize_email(email).lower(), **extra)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra):
        extra.update(is_staff=True, is_superuser=True)
        return self.create_user(email, password, **extra)


class User(AbstractBaseUser, PermissionsMixin):
    id = models.UUIDField(default=uuid.uuid4, primary_key=True, editable=False)
    name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    apodo = models.CharField(max_length=50, blank=True)
    birth_date = models.DateField()
    budget = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    email = models.EmailField(unique=True)
    phone_number = models.CharField(
        max_length=16,
        blank=True,
        validators=[
            RegexValidator(regex=r"^\+?\d{9,15}$", message="Ingresa un número válido.")
        ],
    )
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["name", "last_name", "birth_date"]

    class Meta:
        db_table = "users"
        verbose_name = "Usuario"
        indexes = [models.Index(fields=["is_active"])]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(budget__gte=0), name="user_budget_non_negative"
            ),
        ]

    def __str__(self):
        return self.name