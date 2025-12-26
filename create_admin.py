import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'assistant_backend.settings')
django.setup()

from django.contrib.auth.models import User

# Create superuser
user, created = User.objects.get_or_create(
    username='admin',
    defaults={
        'email': 'admin@localhost.com',
        'is_staff': True,
        'is_superuser': True,
    }
)

if created:
    user.set_password('admin')
    user.save()
    print("✅ Superuser 'admin' created with password 'admin'")
else:
    user.set_password('admin')
    user.save()
    print("✅ Superuser 'admin' password updated to 'admin'")

print("Access Django admin at: http://localhost:8000/admin/")
