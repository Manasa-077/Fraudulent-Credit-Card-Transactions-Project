"""
URL configuration for detector app.
"""
from django.urls import path
from . import views

app_name = 'detector'

urlpatterns = [
    # Authentication
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    
    # Main application
    path('', views.home, name='home'),
    path('predict/', views.predict, name='predict'),
    path('result/', views.result, name='result'),
    path('batch-results/', views.batch_results, name='batch_results'),
    path('performance/', views.performance, name='performance'),
    
    # Admin
    path('admin-panel/', views.admin_panel, name='admin_panel'),
    path('manage-users/', views.manage_users, name='manage_users'),
    path('admin/monitoring/', views.admin_monitoring, name='admin_monitoring'),
    path('admin/profile/', views.admin_profile, name='admin_profile'),
    
    # Admin Options
    path('admin/retrain-model/', views.retrain_model, name='retrain_model'),
    path('admin/export-statistics/', views.export_statistics, name='export_statistics'),
    path('admin/clear-old-data/', views.clear_old_data, name='clear_old_data'),
]
