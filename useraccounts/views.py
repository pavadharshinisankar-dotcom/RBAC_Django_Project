
from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .decorators import permission_required
from .models import AuditLog


@permission_required('view_dashboard')
def test_permission(request):

    AuditLog.objects.create(
        user_id=request.user.id,
        action='Dashboard Access',
        details='User accessed the dashboard successfully.'
    )

    return render(request, 'core/dashboard.html')


# View Users
def user_list(request):
    users = User.objects.all()
    return render(request, 'core/user_list.html', {'users': users})


# Add User
def user_create(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if not username or not password:
            messages.error(request, 'Username and password are required.')
            return redirect('add_user')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('add_user')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        AuditLog.objects.create(
            user_id=request.user.id,
            action='User Created',
            details=f'Created user: {username}'
        )

        return redirect('users')

    return render(request, 'core/user_form.html')


# Edit User
def user_edit(request, id):

    user = get_object_or_404(User, id=id)

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')

        if not username:
            messages.error(request, 'Username is required.')
            return redirect('edit_user', id=id)

        if User.objects.exclude(id=id).filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('edit_user', id=id)

        user.username = username
        user.email = email
        user.save()

        AuditLog.objects.create(
            user_id=request.user.id,
            action='User Updated',
            details=f'Updated user: {username}'
        )

        return redirect('users')

    return render(request, 'core/user_form.html', {'user': user})


# Delete User
def user_delete(request, id):

    user = get_object_or_404(User, id=id)

    if request.method == 'POST':

        username = user.username

        user.delete()

        AuditLog.objects.create(
            user_id=request.user.id,
            action='User Deleted',
            details=f'Deleted user: {username}'
        )

        return redirect('users')

    return render(request, 'core/user_confirm_delete.html', {'user': user})
