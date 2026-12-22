
from core.models import RolePermission
from useraccounts.models import UserRole


def dynamic_menu(request):
    menu_items = []

    if not request.user.is_authenticated:
        return {'menu_items': menu_items}

    if request.user.is_superuser:
        menu_items = [
            {'name': 'Dashboard', 'url': '/'},
            {'name': 'Users', 'url': '/users/'},
            {'name': 'Roles', 'url': '/roles/'},
            {'name': 'Permissions', 'url': '/permissions/'},
        ]
        return {'menu_items': menu_items}

    user_roles = UserRole.objects.filter(
        user=request.user
    ).select_related('role')

    role_ids = user_roles.values_list('role_id', flat=True)

    permissions = RolePermission.objects.filter(
        role_id__in=role_ids
    ).select_related('permission')

    for item in permissions:
        permission = item.permission

        menu_items.append({
            'name': permission.name,
            'url': getattr(permission, 'url', '#')
        })

    return {'menu_items': menu_items}
