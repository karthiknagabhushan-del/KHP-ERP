from django.test import TestCase
from django.urls import reverse

from accounts.models import User


class UserManagerTests(TestCase):
    def test_create_user(self):
        user = User.objects.create_user(email="staff@khp.test", password="pw12345!")
        self.assertEqual(user.email, "staff@khp.test")
        self.assertEqual(user.role, User.Role.STAFF)
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)
        self.assertTrue(user.check_password("pw12345!"))

    def test_create_user_without_email_raises(self):
        with self.assertRaises(ValueError):
            User.objects.create_user(email="", password="pw12345!")

    def test_create_superuser(self):
        admin = User.objects.create_superuser(
            email="admin@khp.test", password="pw12345!"
        )
        self.assertTrue(admin.is_staff)
        self.assertTrue(admin.is_superuser)
        self.assertEqual(admin.role, User.Role.ADMIN)
        self.assertTrue(admin.is_admin)

    def test_str_uses_full_name_or_email(self):
        user = User.objects.create_user(email="jane@khp.test", password="pw12345!")
        self.assertEqual(str(user), "jane@khp.test")
        user.first_name = "Jane"
        user.last_name = "Doe"
        user.save()
        self.assertEqual(str(user), "Jane Doe")


class UserAdminActionTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(
            email="admin@khp.test", password="pw12345!"
        )
        self.client.force_login(self.admin)
        self.staff = User.objects.create_user(
            email="staff@khp.test", password="pw12345!"
        )

    def test_deactivate_users_action(self):
        url = reverse("khp_admin:accounts_user_changelist")
        response = self.client.post(
            url,
            {
                "action": "deactivate_users",
                "_selected_action": [self.staff.pk],
            },
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.staff.refresh_from_db()
        self.assertFalse(self.staff.is_active)

    def test_deactivate_users_action_skips_self(self):
        url = reverse("khp_admin:accounts_user_changelist")
        self.client.post(
            url,
            {
                "action": "deactivate_users",
                "_selected_action": [self.admin.pk, self.staff.pk],
            },
            follow=True,
        )
        self.admin.refresh_from_db()
        self.staff.refresh_from_db()
        self.assertTrue(self.admin.is_active)
        self.assertFalse(self.staff.is_active)

    def test_activate_users_action(self):
        self.staff.is_active = False
        self.staff.save()
        url = reverse("khp_admin:accounts_user_changelist")
        self.client.post(
            url,
            {
                "action": "activate_users",
                "_selected_action": [self.staff.pk],
            },
            follow=True,
        )
        self.staff.refresh_from_db()
        self.assertTrue(self.staff.is_active)
