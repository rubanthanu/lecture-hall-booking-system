from rest_framework.permissions import BasePermission


class IsBookingOwnerOrAdministrator(BasePermission):

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
        )

    def has_object_permission(self, request, view, obj):
        return (
            request.user.role == "admin"
            or obj.requested_by_id == request.user.id
        )