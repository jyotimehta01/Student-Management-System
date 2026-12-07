from django.db import models

# Create your models here.
from django.db import models


class Event(models.Model):

    EVENT_TYPES = [
        ('Academic', 'Academic'),
        ('Examination', 'Examination'),
        ('Holiday', 'Holiday'),
        ('Other', 'Other'),
    ]

    title = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    event_date = models.DateField()

    event_type = models.CharField(
        max_length=20,
        choices=EVENT_TYPES,
        default='Other'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['event_date']