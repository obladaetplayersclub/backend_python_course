from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from .models import Post

class PostAPITests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(username='JUSSIAR', password='jussiarpassword')
        self.post = Post.objects.create(
            title="Проверка ДЗ",
            content="Проверка дз от Окриашвили",
            author=self.user
        )
        self.list_url = '/api/posts/'
        self.detail_url = f'/api/posts/{self.post.id}/'
        self.stats_url = '/api/posts/global_stats/'

    def test_get_posts_list(self):
        response = self.client.get(self.list_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 3)

    def test_create_post_unauthorized(self):
        data = {'title': 'Новый пост', 'content': 'Текст'}

        response = self.client.post(self.list_url, data)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(Post.objects.count(), 3)

    def test_create_post_authorized(self):
        self.client.force_authenticate(user=self.user)
        data = {'title': 'Новый пост', 'content': 'Текст'}

        response = self.client.post(self.list_url, data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Post.objects.count(), 4)

    def test_global_stats(self):
        response = self.client.get(self.stats_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('total_posts', response.data)
        self.assertEqual(response.data['total_posts'], 3)

    def test_delete_post_by_author(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.delete(self.detail_url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Post.objects.count(), 2)