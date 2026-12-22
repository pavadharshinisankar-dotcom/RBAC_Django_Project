
from django.urls import path

from .views import (
    DashboardView,
    UserListView,
    UserCreateView,
    UserUpdateView,
    UserDeleteView,
    RoleListView,
    RoleCreateView,
    RoleUpdateView,
    RoleDeleteView,
    PermissionListView,
    PermissionCreateView,
    PermissionUpdateView,
    PermissionDeleteView,
    RolePermissionCreateView,
    RolePermissionListView,
    RolePermissionUpdateView,
    RolePermissionDeleteView,
    UserRoleListView,
    UserRoleCreateView,
    UserRoleDeleteView,
    AuditLogListView,
    AuditReportView,
    AuditPDFExportView,
    AuditExcelExportView,
    UserActivityAnalyticsView,
)

urlpatterns = [
    path('', DashboardView.as_view(), name='dashboard'),

    # Users
    path('users/', UserListView.as_view(), name='users'),
    path('users/add/', UserCreateView.as_view(), name='add_user'),
    path('users/edit/<int:pk>/', UserUpdateView.as_view(), name='edit_user'),
    path('users/delete/<int:pk>/', UserDeleteView.as_view(), name='delete_user'),

    # User Roles
    path('user-roles/', UserRoleListView.as_view(), name='user_roles'),
    path('user-roles/add/', UserRoleCreateView.as_view(), name='add_user_role'),
    path('user-roles/delete/<int:pk>/', UserRoleDeleteView.as_view(), name='delete_user_role'),

    # Roles
    path('roles/', RoleListView.as_view(), name='roles'),
    path('roles/add/', RoleCreateView.as_view(), name='add_role'),
    path('roles/edit/<int:pk>/', RoleUpdateView.as_view(), name='edit_role'),
    path('roles/delete/<int:pk>/', RoleDeleteView.as_view(), name='delete_role'),

    # Permissions
    path('permissions/', PermissionListView.as_view(), name='permissions'),
    path('permissions/add/', PermissionCreateView.as_view(), name='add_permission'),
    path('permissions/edit/<int:pk>/', PermissionUpdateView.as_view(), name='edit_permission'),
    path('permissions/delete/<int:pk>/', PermissionDeleteView.as_view(), name='delete_permission'),

    # Role Permissions
    path('role-permissions/', RolePermissionListView.as_view(), name='role_permissions'),
    path('role-permissions/add/', RolePermissionCreateView.as_view(), name='add_role_permission'),
    path('role-permissions/edit/<int:pk>/', RolePermissionUpdateView.as_view(), name='edit_role_permission'),
    path('role-permissions/delete/<int:pk>/', RolePermissionDeleteView.as_view(), name='delete_role_permission'),

    # Audit Logs
    path('audit-logs/', AuditLogListView.as_view(), name='audit_logs'),

    # Audit Reports
        # Audit Reports
    path('audit-reports/', AuditReportView.as_view(), name='audit_reports'),

    # User Activity Analytics
    path('user-activity-analytics/', UserActivityAnalyticsView.as_view(), name='user_activity_analytics'),
    # PDF Export
    path('export-audit-pdf/', AuditPDFExportView.as_view(), name='export_audit_pdf'),
    # Excel Export
    path('export-audit-excel/', AuditExcelExportView.as_view(), name='export_audit_excel'),
]

