#!/usr/bin/env python
"""Verify admin views are properly registered."""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fraud_detection.settings')
django.setup()

from django.urls import reverse, get_resolver
from detector import views

# Get all URL patterns
resolver = get_resolver()
url_patterns = resolver.url_patterns

print("[VERIFICATION] Checking if admin views are registered\n")

# Check if admin_monitoring view is callable
if hasattr(views, 'admin_monitoring'):
    print("[OK] admin_monitoring function exists in views.py")
else:
    print("[FAIL] admin_monitoring function NOT found in views.py")

# Check if admin_profile view is callable
if hasattr(views, 'admin_profile'):
    print("[OK] admin_profile function exists in views.py")
else:
    print("[FAIL] admin_profile function NOT found in views.py")

# Check URL mappings
print("\n[URL MAPPINGS] Checking if routes are registered:")
found_monitoring = False
found_profile = False

for pattern in resolver.url_patterns:
    pattern_str = str(pattern.pattern)
    if 'admin/monitoring' in pattern_str:
        found_monitoring = True
        print(f"[OK] Found URL pattern: {pattern.pattern}")
    if 'admin/profile' in pattern_str:
        found_profile = True
        print(f"[OK] Found URL pattern: {pattern.pattern}")

if not found_monitoring:
    print("[FAIL] URL pattern for admin/monitoring/ NOT found")
if not found_profile:
    print("[FAIL] URL pattern for admin/profile/ NOT found")

# Try to reverse the URLs
print("\n[URL REVERSAL] Testing reverse URL lookup:")
try:
    monitoring_url = reverse('detector:admin_monitoring')
    print(f"[OK] admin_monitoring URL: {monitoring_url}")
except Exception as e:
    print(f"[FAIL] Cannot reverse admin_monitoring: {e}")

try:
    profile_url = reverse('detector:admin_profile')
    print(f"[OK] admin_profile URL: {profile_url}")
except Exception as e:
    print(f"[FAIL] Cannot reverse admin_profile: {e}")

print("\n[STATUS] Admin views verification complete!")
