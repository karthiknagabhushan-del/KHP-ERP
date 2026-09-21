# KHP-ERP
Enterprise ERP for KHP Projects

## Admin module

The admin module is a Django project with a custom-branded admin site at `/admin/`.

- **accounts** — custom `User` model (email login) with roles: Admin, Manager, Staff.
- **administration** — `Department`, `SystemConfiguration` (key/value app settings), and
  `AuditLog` (read-only trail mirroring every admin create/update/delete action).

### Setup

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py seed_admin_groups   # creates Admin/Manager/Staff groups
python manage.py createsuperuser
python manage.py runserver
```

Visit `http://localhost:8000/admin/` and sign in.
