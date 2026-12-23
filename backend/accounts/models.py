from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import AbstractUser, UserManager


class CustomUserManager(UserManager):

    def create_superuser(self, username, email=None, password=None, **extra_fields):
        extra_fields.setdefault("role", "admin")
        return super().create_superuser(
            username, email, password, **extra_fields
        )


class User(AbstractUser):

    class Role(models.TextChoices):
        ADMIN = "admin", "Administrator"
        LECTURER = "lecturer", "Lecturer"
        STUDENT = "student", "Student Representative"

    email = models.EmailField(unique=True)

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.LECTURER
    )

    department = models.ForeignKey(
        "resources.Department",
        on_delete=models.PROTECT,
        null=True,
        blank=True
    )

    registration_number = models.CharField(
        max_length=50,
        unique=True,
        null=True,
        blank=True
    )

    batch = models.CharField(
        max_length=20,
        blank=True
    )

    objects = CustomUserManager()

    def __str__(self):
        return self.username