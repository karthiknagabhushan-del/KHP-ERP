from django.contrib.admin.models import ADDITION, CHANGE, DELETION, LogEntry
from django.db.models.signals import post_save
from django.dispatch import receiver

from administration.models import AuditLog

_ACTION_MAP = {
    ADDITION: AuditLog.Action.CREATE,
    CHANGE: AuditLog.Action.UPDATE,
    DELETION: AuditLog.Action.DELETE,
}


@receiver(post_save, sender=LogEntry)
def mirror_admin_log_entry(sender, instance, created, **kwargs):
    """Mirror every django-admin LogEntry into our AuditLog table.

    LogEntry rows are deleted along with the user that created them
    (Django's admin cascades on user delete), so we keep an independent
    copy that survives account removal.
    """
    if not created:
        return

    AuditLog.objects.create(
        actor_id=instance.user_id,
        action=_ACTION_MAP.get(instance.action_flag, AuditLog.Action.UPDATE),
        model_name=(
            instance.content_type.model if instance.content_type else "unknown"
        ),
        object_id=instance.object_id or "",
        object_repr=instance.object_repr,
        changes={"message": instance.change_message},
    )
