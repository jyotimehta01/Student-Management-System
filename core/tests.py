from django.test import TestCase
from django.urls import reverse


class DashboardTests(TestCase):

    def test_dashboard_page_loads(self):
        response = self.client.get(reverse('dashboard'))

        self.assertEqual(response.status_code, 200)

    def test_dashboard_uses_correct_template(self):
        response = self.client.get(reverse('dashboard'))

        self.assertTemplateUsed(response, 'dashboard.html')


class ReportsTests(TestCase):

    def test_reports_page_loads(self):
        response = self.client.get(
            reverse('reports:report_dashboard')
        )

        self.assertEqual(response.status_code, 200)

    def test_reports_uses_correct_template(self):
        response = self.client.get(
            reverse('reports:report_dashboard')
        )

        self.assertTemplateUsed(
            response,
            'reports/report_dashboard.html'
        )