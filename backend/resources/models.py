from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=150, unique=True)
    code = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.name
from django.core.validators import MinValueValidator


class LectureHall(models.Model):

    name = models.CharField(max_length=150, unique=True)

    capacity = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )

    location = models.CharField(max_length=200)

    facilities = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name