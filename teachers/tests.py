from django.test import TestCase
from django.urls import reverse
from .models import Teacher


class TeacherTests(TestCase):

    def setUp(self):
        self.teacher = Teacher.objects.create(
            employee_id='TCH001',
            full_name='Test Teacher',
            gender='Male',
            email='testteacher@example.com',
            phone='9876543210',
            qualification='MCA',
            specialization='Computer Science',
            experience=5,
            joining_date='2026-01-01',
            address='Delhi'
        )

    def test_teacher_creation(self):
        self.assertEqual(Teacher.objects.count(), 1)

    def test_teacher_list_page_loads(self):
        response = self.client.get(
            reverse('teachers:teacher_list')
        )
        self.assertEqual(response.status_code, 200)

    def test_teacher_detail_page_loads(self):
        response = self.client.get(
            reverse(
                'teachers:teacher_detail',
                args=[self.teacher.pk]
            )
        )
        self.assertEqual(response.status_code, 200)

    def test_teacher_name_is_correct(self):
        self.assertEqual(
            self.teacher.full_name,
            'Test Teacher'
        )