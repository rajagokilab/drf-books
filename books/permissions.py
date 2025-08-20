# books/permissions.py
from rest_framework.permissions import BasePermission, SAFE_METHODS


class OnlyAdminCanDelete(BasePermission):
    message = "Only admins can delete books."


def has_permission(self, request, view):
# Allow all requests except DELETE; DELETE requires staff (admin)
    if request.method == "DELETE":
        return bool(request.user and request.user.is_staff)
    return True

