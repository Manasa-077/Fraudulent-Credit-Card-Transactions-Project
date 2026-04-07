from django.db import models
from django.contrib.auth.models import User

class LoginHistory(models.Model):
    """Track user login activities"""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    login_time = models.DateTimeField(auto_now_add=True)
    ip_address = models.CharField(max_length=50, blank=True)
    user_agent = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-login_time']
        verbose_name_plural = "Login Histories"
    
    def __str__(self):
        return f"{self.user.username} - {self.login_time}"


class PredictionHistory(models.Model):
    """Track prediction activities"""
    PREDICTION_TYPES = [
        ('single', 'Single Transaction'),
        ('batch', 'Batch Upload'),
    ]
    
    RESULT_CHOICES = [
        (0, 'Legitimate'),
        (1, 'Fraudulent'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    prediction_type = models.CharField(max_length=10, choices=PREDICTION_TYPES)
    result = models.IntegerField(choices=RESULT_CHOICES)
    confidence = models.FloatField(default=0.0)
    prediction_time = models.DateTimeField(auto_now_add=True)
    
    # Optional fields for batch predictions
    batch_count = models.IntegerField(default=1)  # Number of transactions in batch
    
    class Meta:
        ordering = ['-prediction_time']
        verbose_name_plural = "Prediction Histories"
        indexes = [
            models.Index(fields=['-prediction_time']),
            models.Index(fields=['user', '-prediction_time']),
        ]
    
    def __str__(self):
        return f"{self.user.username} - {self.get_prediction_type_display()} - {self.prediction_time}"


class LogoutHistory(models.Model):
    """Track user logout activities"""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    logout_time = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-logout_time']
        verbose_name_plural = "Logout Histories"
    
    def __str__(self):
        return f"{self.user.username} - {self.logout_time}"

