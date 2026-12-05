from django.db import models
from teachers.models import Teacher


class Course(models.Model):

    course_code = models.CharField(max_length=20, unique=True)
    course_name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    duration = models.CharField(max_length=100)
    fees = models.DecimalField(max_digits=10, decimal_places=2)

    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='courses'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.course_code} - {self.course_name}"

    class Meta:
        ordering = ['course_name']