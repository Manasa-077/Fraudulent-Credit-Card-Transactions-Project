#!/usr/bin/env python
"""Create test admin user for testing."""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fraud_detection.settings')
django.setup()

from django.contrib.auth.models import User
from detector.models import LoginHistory, PredictionHistory, LogoutHistory

# Create test admin user
admin, created = User.objects.get_or_create(
    username='testadmin',
    defaults={
        'email': 'admin@test.com',
        'is_staff': True,
        'is_superuser': True
    }
)

if created:
    admin.set_password('testpass123')
    admin.save()
    print("[OK] Test admin user created: testadmin / testpass123")
else:
    print("[OK] Test admin user already exists: testadmin")
    admin.is_staff = True
    admin.is_superuser = True
    admin.save()
    print("[OK] Verified admin is_staff=True")

# Get statistics
test_logins = LoginHistory.objects.filter(user=admin).count()
test_predictions = PredictionHistory.objects.filter(user=admin).count()
test_logouts = LogoutHistory.objects.filter(user=admin).count()

print(f"[OK] Admin has {test_logins} logins")
print(f"[OK] Admin has {test_predictions} predictions")
print(f"[OK] Admin has {test_logouts} logouts")
print(f"[OK] Admin is_staff: {admin.is_staff}")
print(f"[OK] Admin is_superuser: {admin.is_superuser}")
