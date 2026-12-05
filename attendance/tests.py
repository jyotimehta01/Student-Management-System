from django.test import TestCase
from django.urls import reverse
from students.models import Student
from .models import Attendance


class AttendanceTests(TestCase):

    def setUp(self):
        self.student = Student.objects.create(
            admission_number='ATT001',
            full_name='Attendance Student',
            gender='Male',
            date_of_birth='2005-05-15',
            email='attendance@example.com',
            phone='9876543210',
            address='Delhi',
            admission_date='2026-01-01'
        )

        self.attendance = Attendance.objects.create(
            student=self.student,
            date='2026-01-05',
            status='Present',
            remarks='On time'
        )

    def test_attendance_creation(self):
        self.assertEqual(Attendance.objects.count(), 1)

    def test_attendance_list_page_loads(self):
        response = self.client.get(
            reverse('attendance:attendance_list')
        )
        self.assertEqual(response.status_code, 200)

    def test_attendance_status_is_correct(self):
        self.assertEqual(self.attendance.status, 'Present')

    def test_duplicate_attendance_not_allowed(self):
        from django.db import IntegrityError, transaction

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Attendance.objects.create(
                    student=self.student,
                    date='2026-01-05',
                    status='Absent'
                )