from django.contrib.admin.models import ADDITION, LogEntry
from django.contrib.contenttypes.models import ContentType
from django.test import TestCase
from django.urls import reverse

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


class DepartmentAdminActionTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(
            email="admin@khp.test", password="pw12345!"
        )
        self.client.force_login(self.admin)
        self.department = Department.objects.create(name="Ops", code="OPS")

    def test_deactivate_departments_action(self):
        url = reverse("khp_admin:administration_department_changelist")
        self.client.post(
            url,
            {
                "action": "deactivate_departments",
                "_selected_action": [self.department.pk],
            },
            follow=True,
        )
        self.department.refresh_from_db()
        self.assertFalse(self.department.is_active)

    def test_activate_departments_action(self):
        self.department.is_active = False
        self.department.save()
        url = reverse("khp_admin:administration_department_changelist")
        self.client.post(
            url,
            {
                "action": "activate_departments",
                "_selected_action": [self.department.pk],
            },
            follow=True,
        )
        self.department.refresh_from_db()
        self.assertTrue(self.department.is_active)


class AdminDashboardTests(TestCase):
    def test_index_shows_dashboard_stats(self):
        admin = User.objects.create_superuser(
            email="admin@khp.test", password="pw12345!"
        )
        self.client.force_login(admin)
        Department.objects.create(name="Finance", code="FIN")

        response = self.client.get(reverse("khp_admin:index"))

        self.assertEqual(response.status_code, 200)
        stats = response.context["dashboard_stats"]
        self.assertEqual(stats["user_count"], 1)
        self.assertEqual(stats["department_count"], 1)
        self.assertContains(response, "Overview")
