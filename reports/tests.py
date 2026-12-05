from django.test import TestCase
from django.urls import reverse

from students.models import Student
from teachers.models import Teacher
from courses.models import Course
from attendance.models import Attendance
from results.models import Result


class ReportsTests(TestCase):

    def setUp(self):
        self.student = Student.objects.create(
            admission_number='REP001',
            full_name='Report Student',
            gender='Male',
            date_of_birth='2005-05-15',
            email='reportstudent@example.com',
            phone='9876543210',
            address='Delhi',
            admission_date='2026-01-01'
        )

        self.teacher = Teacher.objects.create(
            employee_id='REP-TCH01',
            full_name='Report Teacher',
            gender='Male',
            email='reportteacher@example.com',
            phone='9876543211',
            qualification='MCA',
            specialization='Computer Science',
            experience=5,
            joining_date='2026-01-01',
            address='Delhi'
        )

        self.course = Course.objects.create(
            course_code='REP-CRS01',
            course_name='Python Programming',
            description='Python course',
            duration='6 Months',
            fees=15000,
            teacher=self.teacher
        )

        Attendance.objects.create(
            student=self.student,
            date='2026-01-05',
            status='Present'
        )

        Attendance.objects.create(
            student=self.student,
            date='2026-01-06',
            status='Absent'
        )

        Attendance.objects.create(
            student=self.student,
            date='2026-01-07',
            status='Leave'
        )

        Result.objects.create(
            student=self.student,
            course=self.course,
            exam_name='Mid Term',
            marks_obtained=80,
            total_marks=100,
            result_date='2026-01-10'
        )

        Result.objects.create(
            student=self.student,
            course=self.course,
            exam_name='Final Exam',
            marks_obtained=20,
            total_marks=100,
            result_date='2026-01-15'
        )

    def test_report_counts(self):
        response = self.client.get(
            reverse('reports:report_dashboard')
        )

        self.assertEqual(response.status_code, 200)

        self.assertEqual(response.context['total_students'], 1)
        self.assertEqual(response.context['total_teachers'], 1)
        self.assertEqual(response.context['total_courses'], 1)

        self.assertEqual(response.context['total_attendance'], 3)
        self.assertEqual(response.context['present_count'], 1)
        self.assertEqual(response.context['absent_count'], 1)
        self.assertEqual(response.context['leave_count'], 1)

    def test_report_pass_fail_counts(self):
        response = self.client.get(
            reverse('reports:report_dashboard')
        )

        self.assertEqual(response.context['total_results'], 2)
        self.assertEqual(response.context['pass_count'], 1)
        self.assertEqual(response.context['fail_count'], 1)