from http import HTTPStatus

from django.test import TestCase

from .models import Task


class TaskAPITest(TestCase):
    def test_list_tasks(self):
        Task.objects.create(title='Read', description='A sample task')
        response = self.client.get('/api/tasks/')
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertEqual(response.json()[0]['title'], 'Read')

    def test_create_task(self):
        response = self.client.post('/api/tasks/', {
            'title': 'Write',
            'description': 'A new task',
        })
        self.assertEqual(response.status_code, HTTPStatus.CREATED)
        self.assertTrue(Task.objects.filter(title='Write').exists())
