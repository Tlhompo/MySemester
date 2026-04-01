from django.db import models

class Issue(models.Model):
    STATUS_CHOICES = [
        ('Reported', 'Reported'),
        ('In Progress', 'In Progress'),
        ('Resolved', 'Resolved'),
    ]

    category = models.CharField(max_length=100)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Reported')

    def __str__(self):
        return self.category
