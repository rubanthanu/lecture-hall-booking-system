
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):

    list_display = (
        "username",
        "email",
        "role",
        "department",
        "is_active",
    )

    list_filter = (
        "role",
        "department",
        "is_active",
    )

    fieldsets = BaseUserAdmin.fieldsets + (
        ("Booking System", {
            "fields": (
                "role",
                "department",
                "registration_number",
                "batch",
            )
        }),
    )

    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ("Booking System", {
            "fields": (
                "email",
                "role",
                "department",
                "registration_number",
                "batch",
            )
        }),
    )