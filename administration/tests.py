from django.contrib.admin.models import ADDITION, LogEntry
from django.contrib.contenttypes.models import ContentType
from django.test import TestCase

from accounts.models import User
from administration.models import AuditLog, Department, SystemConfiguration


class DepartmentModelTests(TestCase):
    def test_str_returns_name(self):
        department = Department.objects.create(name="Engineering", code="ENG")
        self.assertEqual(str(department), "Engineering")


class SystemConfigurationModelTests(TestCase):
    def test_str_returns_key(self):
        config = SystemConfiguration.objects.create(key="SITE_NAME", value="KHP-ERP")
        self.assertEqual(str(config), "SITE_NAME")


class AuditLogSignalTests(TestCase):
    def test_log_entry_creates_audit_log(self):
        user = User.objects.create_superuser(
            email="admin@khp.test", password="pw12345!"
        )
        department = Department.objects.create(name="Sales", code="SLS")
        content_type = ContentType.objects.get_for_model(Department)

        LogEntry.objects.log_action(
            user_id=user.pk,
            content_type_id=content_type.pk,
            object_id=department.pk,
            object_repr=str(department),
            action_flag=ADDITION,
            change_message="Added.",
        )

        self.assertEqual(AuditLog.objects.count(), 1)
        entry = AuditLog.objects.first()
        self.assertEqual(entry.actor, user)
        self.assertEqual(entry.action, AuditLog.Action.CREATE)
        self.assertEqual(entry.model_name, "department")
        self.assertEqual(entry.object_repr, "Sales")
