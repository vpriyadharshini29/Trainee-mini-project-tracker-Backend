from django.db import models
from django.contrib.auth.models import User

# Project model stores mini project information.
class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    # assignedTo will store the username (email) of the trainee for simplicity.
    assignedTo = models.CharField(max_length=150)
    priority = models.CharField(max_length=20, default='medium')
    dueDate = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=30, default='new')
    createdAt = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
