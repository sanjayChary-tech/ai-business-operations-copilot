from django.urls import reverse
from rest_framework import status
from rest_framework.test import APISimpleTestCase


class HealthCheckTests(APISimpleTestCase):

    def test_health_check_returns_success(self):

        url = reverse("health-check")
#The difference is that automated testing does not require an external HTTP server or network connection.
        response = self.client.get(
            url,
            HTTP_ACCEPT="application/json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            response.json(),
            {
                "status": "healthy",
                "service": "AI Business Operations Copilot"
            }
        )

    def test_health_check_rejects_post(self):

        url = reverse("health-check")

        response = self.client.post(url)

        self.assertEqual(
            response.status_code,
            status.HTTP_405_METHOD_NOT_ALLOWED
        )

    def test_invalid_url_returns_not_found(self):

        response = self.client.get(
            "/api/v1/nonexistent/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND
        )