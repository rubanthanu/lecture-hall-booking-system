from django.contrib import admin
from .models import Booking, BookingHistory


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):

    list_display = (
        "hall",
        "requested_by",
        "booking_type",
        "start_at",
        "end_at",
        "status",
    )

    list_filter = ("booking_type", "status")

@admin.register(BookingHistory)
class BookingHistoryAdmin(admin.ModelAdmin):

    list_display = (
        "booking",
        "actor",
        "action",
        "created_at",
    )

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False