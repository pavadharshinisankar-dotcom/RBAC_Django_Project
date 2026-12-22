
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Q, Count
from django.forms import ModelForm
from django.shortcuts import render
from django.utils.decorators import method_decorator
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import (
    TemplateView,
    ListView,
    CreateView,
    UpdateView,
    DeleteView,
)

from reportlab.pdfgen import canvas
from openpyxl import Workbook

from .decorators import permission_required

from .models import (
    Role as CoreRole,
    Permission as CorePermission,
    RolePermission as CoreRolePermission,
)

from useraccounts.models import (
    Role as UserRoleModel,
    UserRole,
    AuditLog,
)


# ---------------- DASHBOARD ----------------

class DashboardView(TemplateView):
    template_name = 'core/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['total_users'] = User.objects.count()
        context['total_roles'] = CoreRole.objects.count()
        context['total_permissions'] = CorePermission.objects.count()
        context['total_role_permissions'] = CoreRolePermission.objects.count()

        context['menu_items'] = [
            {'name': 'Dashboard', 'url': '/'},
            {'name': 'Users', 'url': '/users/'},
            {'name': 'Roles', 'url': '/roles/'},
            {'name': 'Permissions', 'url': '/permissions/'},
            {'name': 'User Roles', 'url': '/user-roles/'},
            {'name': 'Role-Permissions', 'url': '/role-permissions/'},
            {'name': 'Audit Logs', 'url': '/audit-logs/'},
            {'name': 'Audit Reports', 'url': '/audit-reports/'},
            {'name': 'User Activity Analytics', 'url': '/user-activity-analytics/'},
        ]

        return context


# ---------------- USER FORMS ----------------

class UserCreateForm(UserCreationForm):
    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'first_name',
            'last_name',
        ]


class UserUpdateForm(ModelForm):
    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'first_name',
            'last_name',
            'is_active',
        ]


# ---------------- USERS ----------------

class UserListView(ListView):
    model = User
    template_name = 'core/user_list.html'
    context_object_name = 'users'

    def get_queryset(self):
        users = User.objects.all()

        search = self.request.GET.get('search', '')
        status = self.request.GET.get('status', '')

        if search:
            users = users.filter(
                Q(username__icontains=search) |
                Q(email__icontains=search)
            )

        if status == 'active':
            users = users.filter(is_active=True)
        elif status == 'inactive':
            users = users.filter(is_active=False)

        return users


class UserCreateView(CreateView):
    model = User
    form_class = UserCreateForm
    template_name = 'core/user_form.html'
    success_url = reverse_lazy('users')


class UserUpdateView(UpdateView):
    model = User
    form_class = UserUpdateForm
    template_name = 'core/user_form.html'
    success_url = reverse_lazy('users')


class UserDeleteView(DeleteView):
    model = User
    template_name = 'core/user_confirm_delete.html'
    context_object_name = 'user'
    success_url = reverse_lazy('users')


# ---------------- ROLES ----------------

class RoleListView(ListView):
    model = CoreRole
    template_name = 'core/role_list.html'
    context_object_name = 'roles'


class RoleCreateView(CreateView):
    model = CoreRole
    fields = ['name', 'description']
    template_name = 'core/role_form.html'
    success_url = reverse_lazy('roles')


class RoleUpdateView(UpdateView):
    model = CoreRole
    fields = ['name', 'description']
    template_name = 'core/role_form.html'
    success_url = reverse_lazy('roles')


class RoleDeleteView(DeleteView):
    model = CoreRole
    template_name = 'core/role_confirm_delete.html'
    success_url = reverse_lazy('roles')


# ---------------- PERMISSIONS ----------------

@method_decorator(
    permission_required('view_permissions'),
    name='dispatch'
)
class PermissionListView(ListView):
    model = CorePermission
    template_name = 'core/permission_list.html'
    context_object_name = 'permissions'

    def get_queryset(self):
        return CorePermission.objects.all()


class PermissionCreateView(CreateView):
    model = CorePermission
    fields = ['name', 'module']
    template_name = 'core/permission_form.html'
    success_url = reverse_lazy('permissions')


class PermissionUpdateView(UpdateView):
    model = CorePermission
    fields = ['name', 'module']
    template_name = 'core/permission_form.html'
    success_url = reverse_lazy('permissions')


class PermissionDeleteView(DeleteView):
    model = CorePermission
    template_name = 'core/permission_confirm_delete.html'
    success_url = reverse_lazy('permissions')


# ---------------- ROLE PERMISSIONS ----------------

class RolePermissionListView(ListView):
    model = CoreRolePermission
    template_name = 'core/role_permission_list.html'
    context_object_name = 'role_permissions'


class RolePermissionCreateView(CreateView):
    model = CoreRolePermission
    fields = ['role', 'permission']
    template_name = 'core/role_permission_form.html'
    success_url = reverse_lazy('role_permissions')


class RolePermissionUpdateView(UpdateView):
    model = CoreRolePermission
    fields = ['role', 'permission']
    template_name = 'core/role_permission_form.html'
    success_url = reverse_lazy('role_permissions')


class RolePermissionDeleteView(DeleteView):
    model = CoreRolePermission
    template_name = 'core/role_permission_confirm_delete.html'
    success_url = reverse_lazy('role_permissions')


# ---------------- USER ROLES ----------------

class UserRoleListView(ListView):
    model = UserRole
    template_name = 'core/user_role_list.html'
    context_object_name = 'user_roles'


class UserRoleCreateView(CreateView):
    model = UserRole
    fields = ['user', 'role']
    template_name = 'core/user_role_form.html'
    success_url = reverse_lazy('user_roles')


class UserRoleDeleteView(DeleteView):
    model = UserRole
    template_name = 'core/user_role_confirm_delete.html'
    success_url = reverse_lazy('user_roles')


# ---------------- AUDIT LOGS ----------------

class AuditLogListView(ListView):
    model = AuditLog
    template_name = 'core/audit_log_list.html'
    context_object_name = 'audit_logs'
    ordering = ['-timestamp']


# ---------------- AUDIT REPORTS ----------------

class AuditReportView(ListView):
    model = AuditLog
    template_name = 'core/audit_report.html'
    context_object_name = 'audit_logs'
    ordering = ['-timestamp']


# ---------------- USER ACTIVITY ANALYTICS ----------------

class UserActivityAnalyticsView(TemplateView):
    template_name = 'core/user_activity_analytics.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['total_activities'] = AuditLog.objects.count()

        context['action_stats'] = (
            AuditLog.objects
            .values('action')
            .annotate(total=Count('id'))
            .order_by('-total')
        )

        context['user_stats'] = (
            AuditLog.objects
            .values('user_id')
            .annotate(total=Count('id'))
            .order_by('-total')
        )

        return context


# ---------------- PDF EXPORT ----------------

class AuditPDFExportView(TemplateView):

    def get(self, request, *args, **kwargs):
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = (
            'attachment; filename="audit_report.pdf"'
        )

        pdf = canvas.Canvas(response)

        pdf.setFont("Helvetica-Bold", 16)
        pdf.drawString(50, 800, "RBAC Audit Report")

        pdf.setFont("Helvetica", 10)
        y = 760

        logs = AuditLog.objects.all().order_by('-timestamp')

        for log in logs:
            if y < 50:
                pdf.showPage()
                pdf.setFont("Helvetica", 10)
                y = 800

            line = (
                f"ID: {log.id} | User: {log.user_id or 'N/A'} "
                f"| Action: {log.action}"
            )

            pdf.drawString(50, y, line[:110])
            y -= 25

        pdf.save()
        return response


# ---------------- EXCEL EXPORT ----------------

class AuditExcelExportView(TemplateView):

    def get(self, request, *args, **kwargs):
        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Audit Report"

        sheet.append([
            "ID",
            "User ID",
            "Action",
            "Details",
            "Timestamp"
        ])

        logs = AuditLog.objects.all().order_by('-timestamp')

        for log in logs:
            sheet.append([
                log.id,
                log.user_id or "N/A",
                log.action,
                log.details or "",
                str(log.timestamp)
            ])

        response = HttpResponse(
            content_type=(
                'application/vnd.openxmlformats-officedocument.'
                'spreadsheetml.sheet'
            )
        )

        response['Content-Disposition'] = (
            'attachment; filename="audit_report.xlsx"'
        )

        workbook.save(response)
        return response
