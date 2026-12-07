from django.db import models
from courses.models import Course


class Assignment(models.Model):

    title = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='assignments'
    )

    assigned_date = models.DateField()

    due_date = models.DateField()

    total_marks = models.PositiveIntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']