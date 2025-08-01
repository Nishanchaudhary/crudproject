from rest_framework.permissions import BasePermission

class IsInstructor(BasePermission):
    def has_permission(self, request, view):
        # Check if user is authenticated and has instructor role
        return request.user.is_authenticated and request.user.role == 'instructor'

class IsStudent(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'student'

class IsSuperuser(BasePermission):
    def has_permission(self, request, view):
        # Check if user is authenticated and is a superuser
        return request.user.is_authenticated and request.user.is_superuser
    
class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        # Check if user is authenticated and is an admin
        return request.user.is_authenticated and request.user.role == 'admin'