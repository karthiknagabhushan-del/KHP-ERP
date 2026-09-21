from django.contrib.admin import AdminSite


class KHPAdminSite(AdminSite):
    site_header = "KHP-ERP Administration"
    site_title = "KHP-ERP Admin"
    index_title = "Administration Dashboard"

    def index(self, request, extra_context=None):
        from accounts.models import User
        from administration.models import AuditLog, Department

        extra_context = extra_context or {}
        extra_context["dashboard_stats"] = {
            "user_count": User.objects.count(),
            "active_user_count": User.objects.filter(is_active=True).count(),
            "department_count": Department.objects.filter(is_active=True).count(),
            "recent_audit_logs": AuditLog.objects.select_related("actor")[:5],
        }
        return super().index(request, extra_context)


admin_site = KHPAdminSite(name="khp_admin")
