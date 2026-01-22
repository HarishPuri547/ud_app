from django.db import models
from django.contrib.auth.models import User

class Udhaar(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('cleared', 'Cleared'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    friend_name = models.CharField(max_length=100)
    amount = models.IntegerField()
    note = models.TextField(blank=True, null=True)
    date_given = models.DateField()
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='pending'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.friend_name} - ₹{self.amount}"
