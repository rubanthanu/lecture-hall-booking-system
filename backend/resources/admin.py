
from django.contrib import admin

from .models import Department, LectureHall


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):

    list_display = ("id", "name", "code")

    search_fields = ("name", "code")

@admin.register(LectureHall)
class LectureHallAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "capacity",
        "location",
        "is_active",
    )

    list_filter = ("is_active",)

    search_fields = ("name", "location", "facilities")