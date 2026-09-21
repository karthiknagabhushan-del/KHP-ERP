from django.test import TestCase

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
