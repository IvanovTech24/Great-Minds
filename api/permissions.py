from rest_framework import permissions

class IsOwnerOrEditorOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True

        if request.user.groups.filter(name='Editors').exists():
            return True

        return obj.created_by == request.user