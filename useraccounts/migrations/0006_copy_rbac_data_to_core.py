
from django.db import migrations, models
import django.db.models.deletion


def copy_rbac_data(apps, schema_editor):
    db = schema_editor.connection.alias

    CoreRole = apps.get_model('core', 'Role')
    CorePermission = apps.get_model('core', 'Permission')
    CoreModule = apps.get_model('core', 'Module')
    CoreRolePermission = apps.get_model('core', 'RolePermission')

    OldRole = apps.get_model('useraccounts', 'Role')
    OldPermission = apps.get_model('useraccounts', 'Permission')
    OldRolePermission = apps.get_model('useraccounts', 'RolePermission')
    UserRole = apps.get_model('useraccounts', 'UserRole')

    module, _ = CoreModule.objects.using(db).get_or_create(
        name='User Management',
        defaults={'description': 'RBAC user management permissions'}
    )

    role_map = {}
    for old_role in OldRole.objects.using(db).all():
        role, _ = CoreRole.objects.using(db).get_or_create(
            name=old_role.name
        )
        role_map[old_role.id] = role.id

    permission_map = {}
    for old_permission in OldPermission.objects.using(db).all():
        permission, _ = CorePermission.objects.using(db).get_or_create(
            name=old_permission.name,
            module=module
        )
        permission_map[old_permission.id] = permission.id

    for old_mapping in OldRolePermission.objects.using(db).all():
        CoreRolePermission.objects.using(db).get_or_create(
            role_id=role_map[old_mapping.role_id],
            permission_id=permission_map[old_mapping.permission_id]
        )

    for user_role in UserRole.objects.using(db).all():
        user_role.core_role_id = role_map[user_role.role_id]
        user_role.save(using=db, update_fields=['core_role'])


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0001_initial'),
        ('useraccounts', '0005_userrole_unique_user_role'),
    ]

    operations = [
        migrations.RemoveConstraint(
            model_name='userrole',
            name='unique_user_role',
        ),
        migrations.AddField(
            model_name='userrole',
            name='core_role',
            field=models.ForeignKey(
                to='core.role',
                null=True,
                on_delete=django.db.models.deletion.CASCADE,
            ),
        ),
        migrations.RunPython(
            copy_rbac_data,
            migrations.RunPython.noop,
        ),
        migrations.RemoveField(
            model_name='userrole',
            name='role',
        ),
        migrations.RenameField(
            model_name='userrole',
            old_name='core_role',
            new_name='role',
        ),
        migrations.AlterField(
            model_name='userrole',
            name='role',
            field=models.ForeignKey(
                to='core.role',
                on_delete=django.db.models.deletion.CASCADE,
            ),
        ),
        migrations.AddConstraint(
            model_name='userrole',
            constraint=models.UniqueConstraint(
                fields=('user', 'role'),
                name='unique_user_role',
            ),
        ),
    ]
