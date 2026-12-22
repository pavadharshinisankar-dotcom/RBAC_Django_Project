from functools import wraps
from django.shortcuts import redirect
from django.http import HttpResponseForbidden
from useraccounts.models import UserRole


def permission_required(permission_name):

    def decorator(view_func):

        @wraps(view_func)
        def wrapper(request, *args, **kwargs):

            if not request.user.is_authenticated:
                return redirect('login')

            if request.user.is_superuser:
                return view_func(request, *args, **kwargs)

            has_permission = UserRole.objects.filter(
                user_id=request.user.id,
                role__rolepermission__permission__name=permission_name
            ).exists()

            if has_permission:
                return view_func(request, *args, **kwargs)

            return HttpResponseForbidden(
                "You do not have permission to access this page."
            )

        return wrapper

    return decorator