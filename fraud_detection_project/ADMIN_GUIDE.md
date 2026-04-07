# 🔐 ADMIN SETUP GUIDE

## Admin Access Credentials

### Primary Admin Account
- **URL:** `http://127.0.0.1:8000/admin/`
- **Username:** `admin`
- **Password:** `admin123`
- **Status:** ✅ Configured and Active

### Admin Dashboard
- **URL:** `http://127.0.0.1:8000/admin-dashboard/`
- **Purpose:** Custom admin dashboard with system statistics
- **Access:** Staff/Admin users only

---

## 🔑 Admin Interfaces

### 1. Django Admin Panel (`/admin/`)
The professional Django administration interface providing:
- **User Management** - Create, edit, disable users
- **Permissions** - Grant/revoke admin and staff privileges
- **Groups** - Organize users into groups
- **Logs** - View system action logs
- **System Configuration** - Database management

**How to Access:**
1. Open browser: `http://127.0.0.1:8000/admin/`
2. Enter credentials:
   - Username: `admin`
   - Password: `admin123`
3. Click "Log In"

### 2. Admin Dashboard (`/admin-dashboard/`)
Custom dashboard with:
- **System Status Overview** - Quick statistics
- **Model Information** - ML model status
- **User Count** - Total users and admins
- **Management Links** - Quick access to all admin tools
- **System Information** - Django version, database info

**Features:**
- Real-time system monitoring
- Quick action buttons
- Security notices
- Professional interface

---

## 👥 User Management

### Create New Admin User

#### Method 1: Using Admin Panel
1. Login to `/admin/`
2. Click "Users" in the left sidebar
3. Click "Add User"
4. Fill in username and password
5. Check "Staff status" to give admin access
6. Check "Superuser status" for full admin rights
7. Click "Save"

#### Method 2: Using Command Line
```bash
python manage.py createsuperuser --username newadmin --email admin@example.com
```

### Create Student/Regular User
1. Login to `/admin/`
2. Users → Add User
3. Enter username and password
4. Leave "Staff status" unchecked (for regular users)
5. Click "Save"

---

## 🔒 Security Best Practices

### Password Management
- **Change default password immediately** after setup
- Use strong passwords (min 8 characters)
- Include uppercase, lowercase, numbers, symbols
- Never share admin credentials

### To Change Admin Password:
1. Login to `/admin/`
2. Click your username (top right)
3. Click "Change password"
4. Enter old password
5. Enter new password (twice)
6. Click "Change my password"

### Permissions
- Only grant admin access to trusted personnel
- Review user permissions regularly
- Remove inactive users
- Monitor user activities in activity logs

### Database Security
- Keep SQLite database backed up
- Restrict access to `db.sqlite3` file
- Use `SECRET_KEY` in environment variables for production
- Never commit credentials to version control

---

## 📊 Admin Dashboard Features

### System Statistics
- **Total Users:** Number of registered users
- **Admin Accounts:** Count of staff/admin users
- **System Status:** Current system health
- **ML Model Status:** Training and availability

### Management Actions
- **Django Admin Panel:** Full system administration
- **Back to Home:** Return to main application
- **Test Predictions:** Verify model functionality
- **View Performance:** Check ML model metrics

### System Information
- Application version and description
- Technology stack (Django + ML)
- Current user information
- Database type and configuration
- Model accuracy metrics

---

## 🛠️ Admin Tasks

### View All Users
1. Login to `/admin/`
2. Click "Users" in sidebar
3. See list of all registered users
4. Click any user to edit

### Disable User Account
1. Go to Admin Panel → Users
2. Click on user's username
3. Uncheck "Active" checkbox
4. Click "Save"

### Delete User
1. Go to Admin Panel → Users
2. Click on user's username
3. Click "Delete" button at bottom
4. Confirm deletion

### View Activity Logs
1. Go to Admin Panel
2. Click "Log entries" in sidebar
3. See all user actions with timestamps
4. Click any entry for details

---

## 🚀 Advanced Admin Features

### Django ORM Shell Access
Execute Python code to manage data:
```bash
python manage.py shell
>>> from django.contrib.auth.models import User
>>> User.objects.all()  # List all users
>>> u = User.objects.get(username='admin')
>>> u.set_password('newpassword')
>>> u.save()
```

### Database Backup
```bash
# On Windows
copy db.sqlite3 db.backup.sqlite3

# On Mac/Linux
cp db.sqlite3 db.backup.sqlite3
```

### View Database File
- **Location:** `fraud_detection_project/db.sqlite3`
- **Size:** Grows as users interact with system
- **Regular Backups:** Recommended

---

## 📋 Login Flow

```
User visits http://127.0.0.1:8000/admin/
                          ↓
                 Django Admin Login Page
                          ↓
            Enter: admin / admin123
                          ↓
                 Authentication Check
                          ↓
                  Admin Dashboard
```

---

## 🔗 Quick Links

| Page | URL | Purpose |
|------|-----|---------|
| Home | `/` | Application home page |
| Predict | `/predict/` | Make fraud predictions |
| Performance | `/performance/` | View ML metrics |
| Admin Dashboard | `/admin-dashboard/` | Custom admin view |
| Django Admin | `/admin/` | Professional management panel |

---

## ⚠️ Important Notes

1. **Development Server:** Current setup is for development only
2. **Production Deployment:** Change settings for production use
3. **SECRET_KEY:** Change before deploying to production
4. **Debug Mode:** Currently DEBUG=True (set to False in production)
5. **Database:** SQLite is suitable for development/testing only
6. **Admin Access:** Protect admin credentials carefully

---

## 🆘 Troubleshooting

### Can't access `/admin/`
- Ensure Django server is running
- Check if migrations have been applied: `python manage.py migrate`
- Verify admin user exists: `python manage.py createsuperuser`

### Forgot Admin Password
```bash
# Reset password in command line
python manage.py shell
>>> from django.contrib.auth.models import User
>>> u = User.objects.get(username='admin')
>>> u.set_password('newpassword123')
>>> u.save()
```

### Admin Dashboard Not Appearing
- Ensure you logged in with admin credentials
- Check if user has `is_staff=True` permission
- Restart Django server: Press Ctrl+Break and restart

### Database Locked Error
- The database file (db.sqlite3) is being used
- Ensure only one Django server instance is running
- Stop all Python processes: `Get-Process python | Stop-Process`

---

## 📞 Support

For admin-related issues:
1. Check Django documentation: https://docs.djangoproject.com/
2. Review system logs in Admin Panel
3. Test with fresh admin account
4. Verify database integrity

---

**Admin Setup Completed:** ✅
**System Ready:** ✅
**Security Configured:** ✅

Thank you for using the Fraud Detection System!
