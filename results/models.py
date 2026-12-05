from django.db import models
from students.models import Student
from courses.models import Course


class Result(models.Model):
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='results'
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='results'
    )

    exam_name = models.CharField(max_length=150)
    marks_obtained = models.DecimalField(max_digits=6, decimal_places=2)
    total_marks = models.DecimalField(max_digits=6, decimal_places=2)
    result_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-result_date', 'student__full_name']

    def __str__(self):
        return f"{self.student.full_name} - {self.exam_name}"

    @property
    def percentage(self):
        if self.total_marks > 0:
            return round((self.marks_obtained / self.total_marks) * 100, 2)
        return 0


    @property
    def result_status(self):
        if self.percentage >= 33:
            return 'PASS'
        return 'FAIL'