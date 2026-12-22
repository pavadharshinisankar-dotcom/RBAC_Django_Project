
from django.shortcuts import redirect
from django.contrib import messages
from core.models import RolePermission


class RBACMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        protected_paths = {
            '/users/': 'view_users',
            '/roles/': 'manage_roles',
            '/permissions/': 'view_permissions',
            '/role-permissions/': 'manage_roles',
            '/user-roles/': 'manage_roles',
        }

        permission = None

        for path, required_permission in protected_paths.items():
            if request.path.startswith(path):
                permission = required_permission
                break

        if request.path.startswith('/users/add/'):
            permission = 'add_users'
        elif '/users/edit/' in request.path:
            permission = 'edit_users'
        elif '/users/delete/' in request.path:
            permission = 'delete_users'

        if permission and request.user.is_authenticated:

            if request.user.is_superuser:
                return self.get_response(request)

            has_permission = RolePermission.objects.filter(
                role__userrole__user_id=request.user.id,
                permission__name=permission
            ).exists()

            if not has_permission:
                messages.error(
                    request,
                    "You don't have permission to access this page."
                )
                return redirect('/')

        return self.get_response(request)
