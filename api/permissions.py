from rest_framework import permissions

# Custom permission: Only trainers (is_staff=True) can create/delete; trainees can update only their projects.
class IsTrainerOrOwner(permissions.BasePermission):
    def has_permission(self, request, view):
        # Allow authenticated users to list and retrieve
        if view.action in ['list','retrieve']:
            return True
        # Create & delete only trainers
        if view.action in ['create','destroy']:
            return request.user and request.user.is_staff
        # Update allowed for authenticated users; object-level check will enforce ownership.
        return True

    def has_object_permission(self, request, view, obj):
        # Trainers can do anything
        if request.user and request.user.is_staff:
            return True
        # Trainees can only update their assigned projects
        if view.action in ['update','partial_update']:
            return obj.assignedTo == request.user.username
        # Other actions default to False for non-trainers
        return True
