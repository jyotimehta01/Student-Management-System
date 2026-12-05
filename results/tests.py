from django.test import TestCase
from django.urls import reverse
from students.models import Student
from teachers.models import Teacher
from courses.models import Course
from .models import Result


class ResultTests(TestCase):

    def setUp(self):
        self.student = Student.objects.create(
            admission_number='RES001',
            full_name='Result Student',
            gender='Male',
            date_of_birth='2005-05-15',
            email='resultstudent@example.com',
            phone='9876543210',
            address='Delhi',
            admission_date='2026-01-01'
        )

        self.teacher = Teacher.objects.create(
            employee_id='RES-TCH01',
            full_name='Result Teacher',
            gender='Male',
            email='resultteacher@example.com',
            phone='9876543211',
            qualification='MCA',
            specialization='Computer Science',
            experience=5,
            joining_date='2026-01-01',
            address='Delhi'
        )

        self.course = Course.objects.create(
            course_code='RES-CRS01',
            course_name='Python Programming',
            description='Python course',
            duration='6 Months',
            fees=15000,
            teacher=self.teacher
        )

        self.result = Result.objects.create(
            student=self.student,
            course=self.course,
            exam_name='Final Exam',
            marks_obtained=80,
            total_marks=100,
            result_date='2026-01-05'
        )

    def test_result_creation(self):
        self.assertEqual(Result.objects.count(), 1)

    def test_result_list_page_loads(self):
        response = self.client.get(
            reverse('results:result_list')
        )
        self.assertEqual(response.status_code, 200)

    def test_result_percentage(self):
        self.assertEqual(self.result.percentage, 80)

    def test_result_status_pass(self):
        self.assertEqual(self.result.result_status, 'PASS')

    def test_result_status_fail(self):
        self.result.marks_obtained = 20
        self.assertEqual(self.result.result_status, 'FAIL')