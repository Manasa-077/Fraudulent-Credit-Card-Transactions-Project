#!/usr/bin/env python
"""Test admin endpoints."""
import requests

# Test that the home page is accessible
print("[TEST 1] Checking if server is running at http://localhost:8000/")
try:
    response = requests.get('http://localhost:8000/', timeout=2)
    if response.status_code == 302:  # Redirect to login
        print("[OK] Server is responding (redirected to login)")
    else:
        print(f"[OK] Server is responding with status {response.status_code}")
except Exception as e:
    print(f"[ERROR] Server not responding: {e}")

# Test the performance view (should require login)
print("\n[TEST 2] Checking performance view access (should redirect)")
try:
    response = requests.get('http://localhost:8000/performance/', timeout=2, allow_redirects=False)
    if response.status_code == 302:
        print(f"[OK] Performance view redirects to login (status {response.status_code})")
    else:
        print(f"[WARNING] Performance view status: {response.status_code}")
except Exception as e:
    print(f"[ERROR] Cannot test performance view: {e}")

# Test admin monitoring view (should require login)
print("\n[TEST 3] Checking admin monitoring view access (should redirect)")
try:
    response = requests.get('http://localhost:8000/admin/monitoring/', timeout=2, allow_redirects=False)
    if response.status_code == 302:
        print(f"[OK] Admin monitoring view redirects to login (status {response.status_code})")
    else:
        print(f"[WARNING] Admin monitoring view status: {response.status_code}")
except Exception as e:
    print(f"[ERROR] Cannot test admin monitoring view: {e}")

# Test admin profile view (should require login)
print("\n[TEST 4] Checking admin profile view access (should redirect)")
try:
    response = requests.get('http://localhost:8000/admin/profile/', timeout=2, allow_redirects=False)
    if response.status_code == 302:
        print(f"[OK] Admin profile view redirects to login (status {response.status_code})")
    else:
        print(f"[WARNING] Admin profile view status: {response.status_code}")
except Exception as e:
    print(f"[ERROR] Cannot test admin profile view: {e}")

print("\n[OK] All endpoint tests completed!")
