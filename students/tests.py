from django.test import TestCase
from django.urls import reverse
from .models import Student


class StudentTests(TestCase):

    def setUp(self):
        self.student = Student.objects.create(
            admission_number='TEST001',
            full_name='Test Student',
            gender='Male',
            date_of_birth='2005-05-15',
            email='teststudent@example.com',
            phone='9876543210',
            address='Delhi',
            admission_date='2026-01-01'
        )

    def test_student_creation(self):
        self.assertEqual(Student.objects.count(), 1)

    def test_student_list_page_loads(self):
        response = self.client.get(
            reverse('students:student_list')
        )
        self.assertEqual(response.status_code, 200)

    def test_student_detail_page_loads(self):
        response = self.client.get(
            reverse('students:student_detail',
                    args=[self.student.pk])
        )
        self.assertEqual(response.status_code, 200)

    def test_student_name_is_correct(self):
        self.assertEqual(
            self.student.full_name,
            'Test Student'
        )