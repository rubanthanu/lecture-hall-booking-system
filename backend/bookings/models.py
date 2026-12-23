from django.db import models

# Create your models here.
from django.db import models
from django.conf import settings


class Booking(models.Model):

    class BookingType(models.TextChoices):
        BOOKING = "booking", "Booking"
        TIMETABLE = "timetable", "Timetable"
        MAINTENANCE = "maintenance", "Maintenance"

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        CONFIRMED = "confirmed", "Confirmed"
        REJECTED = "rejected", "Rejected"
        CANCELLED = "cancelled", "Cancelled"
        EXPIRED = "expired", "Expired"
        RESCHEDULED = "rescheduled", "Rescheduled"

    hall = models.ForeignKey(
        "resources.LectureHall",
        on_delete=models.PROTECT,
        related_name="bookings"
    )

    requested_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="bookings"
    )

    department = models.ForeignKey(
        "resources.Department",
        on_delete=models.PROTECT,
        null=True,
        blank=True
    )

    booking_type = models.CharField(
        max_length=20,
        choices=BookingType.choices,
        default=BookingType.BOOKING
    )

    start_at = models.DateTimeField()
    end_at = models.DateTimeField()

    attendance = models.PositiveIntegerField(default=0)

    purpose = models.CharField(max_length=200)

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    reason = models.TextField(blank=True)

    reschedule_of = models.ForeignKey(
        "self",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="reschedule_requests"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(
                    end_at__gt=models.F("start_at")
                ),
                name="booking_valid_time_range"
            )
        ]

        indexes = [
            models.Index(
                fields=["hall", "start_at", "end_at"]
            )
        ]

    def __str__(self):
        return f"{self.hall.name} - {self.start_at}"

class BookingHistory(models.Model):

        booking = models.ForeignKey(
            Booking,
            on_delete=models.PROTECT,
            related_name="history"
        )

        actor = models.ForeignKey(
            settings.AUTH_USER_MODEL,
            on_delete=models.SET_NULL,
            null=True,
            blank=True
        )

        action = models.CharField(max_length=50)

        previous_status = models.CharField(
            max_length=20,
            blank=True
        )

        new_status = models.CharField(
            max_length=20,
            blank=True
        )

        details = models.TextField(blank=True)

        created_at = models.DateTimeField(auto_now_add=True)

        def __str__(self):
            return f"{self.booking_id} - {self.action}"