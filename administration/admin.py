from django.contrib.admin import ModelAdmin, register
from django.contrib.auth.models import Group

from administration.models import AuditLog, Department, SystemConfiguration
from khp_erp.admin import admin_site


@register(Department, site=admin_site)
class DepartmentAdmin(ModelAdmin):
    list_display = ("name", "code", "manager", "is_active", "updated_at")
    list_filter = ("is_active",)
    search_fields = ("name", "code")
    autocomplete_fields = ("manager",)


@register(SystemConfiguration, site=admin_site)
class SystemConfigurationAdmin(ModelAdmin):
    list_display = ("key", "value", "updated_at", "updated_by")
    search_fields = ("key", "description")
    readonly_fields = ("updated_at", "updated_by")

    def save_model(self, request, obj, form, change):
        obj.updated_by = request.user
        super().save_model(request, obj, form, change)


@register(AuditLog, site=admin_site)
class AuditLogAdmin(ModelAdmin):
    list_display = ("timestamp", "actor", "action", "model_name", "object_repr")
    list_filter = ("action", "model_name")
    search_fields = ("object_repr", "model_name", "actor__email")
    date_hierarchy = "timestamp"
    readonly_fields = (
        "actor",
        "action",
        "model_name",
        "object_id",
        "object_repr",
        "changes",
        "timestamp",
    )

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


admin_site.register(Group)
