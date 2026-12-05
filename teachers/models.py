from django.db import models


class Teacher(models.Model):

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    employee_id = models.CharField(
        max_length=20,
        unique=True
    )

    full_name = models.CharField(max_length=150)

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    email = models.EmailField(unique=True)

    phone = models.CharField(max_length=15)

    qualification = models.CharField(max_length=150)

    specialization = models.CharField(max_length=150)

    experience = models.PositiveIntegerField(
        help_text="Experience in years"
    )

    joining_date = models.DateField()

    address = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.employee_id} - {self.full_name}"

    class Meta:
        ordering = ['-created_at']
