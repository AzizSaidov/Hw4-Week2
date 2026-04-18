from rest_framework.permissions import BasePermission, SAFE_METHODS


class CoursePermission(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False

        if request.method in SAFE_METHODS:
            return True

        return request.user.role in ['ADMIN', 'TEACHER']

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True

        if request.user.role == 'ADMIN':
            return True

        return obj.teacher == request.user


class LessonPermission(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False

        if request.method in SAFE_METHODS:
            return True

        return request.user.role in ['ADMIN', 'TEACHER']

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True

        if request.user.role == 'ADMIN':
            return True

        return obj.course.teacher == request.user
