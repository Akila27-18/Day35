from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Blog

class BlogAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="testuser", password="12345")
        self.client.login(username="testuser", password="12345")

    def test_v1_crud(self):
        url = "/api/v1/blogs/"
        # Create
        res = self.client.post(url, {"title": "Hello", "content": "World"})
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)

        blog_id = res.data["id"]

        # Read
        res = self.client.get(f"{url}{blog_id}/")
        self.assertEqual(res.status_code, status.HTTP_200_OK)

        # Update
        res = self.client.put(f"{url}{blog_id}/", {"title": "Updated", "content": "World"})
        self.assertEqual(res.status_code, status.HTTP_200_OK)

        # Delete
        res = self.client.delete(f"{url}{blog_id}/")
        self.assertEqual(res.status_code, status.HTTP_204_NO_CONTENT)

    def test_v2_with_category_tags(self):
        url = "/api/v2/blogs/"
        res = self.client.post(url, {"title": "Tech", "content": "AI stuff", "category": "AI", "tags": "ML,Python"})
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        self.assertIn("category", res.data)
        self.assertIn("tags", res.data)

    def test_throttle_limit(self):
        url = "/api/v1/blogs/"
        for i in range(5):
            self.client.post(url, {"title": f"Blog {i}", "content": "Content"})
        res = self.client.post(url, {"title": "Exceed", "content": "Limit"})
        self.assertEqual(res.status_code, status.HTTP_429_TOO_MANY_REQUESTS)
