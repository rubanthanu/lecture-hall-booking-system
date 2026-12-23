from rest_framework.permissions import BasePermission


class IsAdministrator(BasePermission):
    message = "Administrator access is required."

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.role == "admin"
        )


class IsBookingUser(BasePermission):
    message = "You do not have permission to request bookings."

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.role in [
                "admin",
                "lecturer",
                "student",
            ]
        )