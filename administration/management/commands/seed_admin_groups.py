from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand

GROUP_PERMISSIONS = {
    "Admin": None,  # all permissions
    "Manager": [
        "accounts.view_user",
        "accounts.change_user",
        "administration.view_department",
        "administration.change_department",
        "administration.view_systemconfiguration",
        "administration.view_auditlog",
    ],
    "Staff": [
        "accounts.view_user",
        "administration.view_department",
    ],
}


class Command(BaseCommand):
    help = "Create the default Admin/Manager/Staff groups with their permissions."

    def handle(self, *args, **options):
        for group_name, codenames in GROUP_PERMISSIONS.items():
            group, created = Group.objects.get_or_create(name=group_name)

            if codenames is None:
                permissions = Permission.objects.all()
            else:
                permissions = []
                for codename in codenames:
                    app_label, perm_codename = codename.split(".")
                    try:
                        permissions.append(
                            Permission.objects.get(
                                content_type__app_label=app_label,
                                codename=perm_codename,
                            )
                        )
                    except Permission.DoesNotExist:
                        self.stderr.write(
                            self.style.WARNING(f"Permission not found: {codename}")
                        )

            group.permissions.set(permissions)
            verb = "Created" if created else "Updated"
            self.stdout.write(self.style.SUCCESS(f"{verb} group '{group_name}'"))
