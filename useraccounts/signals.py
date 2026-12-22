
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import AuditLog


@receiver(post_save, sender=User)
def log_user_save(sender, instance, created, **kwargs):
    action = "User Created" if created else "User Updated"

    AuditLog.objects.create(
        user_id=instance.id,
        action=action,
        details=f"Username: {instance.username}"
    )


@receiver(post_delete, sender=User)
def log_user_delete(sender, instance, **kwargs):
    AuditLog.objects.create(
        user_id=None,
        action="User Deleted",
        details=f"Username: {instance.username}"
    )
