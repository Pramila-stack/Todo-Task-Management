from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Task(models.Model):
    STATUS_CHOICES = (
        ("pending","PENDING"),
        ("completed","COMPLETED")
    )

    PRIORITY_CHOICES = (
        ("low","LOW"),
        ("medium","MEDIUM"),
        ("high","HIGH")
    )
    title = models.CharField(max_length=100)
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    description = models.TextField()
    category = models.CharField(max_length=50)
    status = models.CharField(max_length=10,choices=STATUS_CHOICES)
    priority = models.CharField(max_length=10,choices=PRIORITY_CHOICES)
    due_date = models.DateField(null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.title
