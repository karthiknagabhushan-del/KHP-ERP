from django.contrib.admin import AdminSite


class KHPAdminSite(AdminSite):
    site_header = "KHP-ERP Administration"
    site_title = "KHP-ERP Admin"
    index_title = "Administration Dashboard"


admin_site = KHPAdminSite(name="khp_admin")
