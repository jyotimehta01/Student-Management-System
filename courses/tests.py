from django.test import TestCase
from django.urls import reverse
from .models import Course
from teachers.models import Teacher


class CourseTests(TestCase):

    def setUp(self):
        self.teacher = Teacher.objects.create(
            employee_id='TCH001',
            full_name='Test Teacher',
            gender='Male',
            email='coursetest@example.com',
            phone='9876543210',
            qualification='MCA',
            specialization='Computer Science',
            experience=5,
            joining_date='2026-01-01',
            address='Delhi'
        )

        self.course = Course.objects.create(
            course_code='CRS001',
            course_name='Python Programming',
            description='Python course for beginners',
            duration='6 Months',
            fees=15000,
            teacher=self.teacher
        )

    def test_course_creation(self):
        self.assertEqual(Course.objects.count(), 1)

    def test_course_list_page_loads(self):
        response = self.client.get(
            reverse('courses:course_list')
        )
        self.assertEqual(response.status_code, 200)

    def test_course_detail_page_loads(self):
        response = self.client.get(
            reverse(
                'courses:course_detail',
                args=[self.course.pk]
            )
        )
        self.assertEqual(response.status_code, 200)

    def test_course_name_is_correct(self):
        self.assertEqual(
            self.course.course_name,
            'Python Programming'
        )