from django.test import TestCase

from .models import Task


class TaskViewsTests(TestCase):
    def test_list_shows_seeded_tasks(self):
        response = self.client.get("/")
        self.assertContains(response, "Open the menu on this row")
        self.assertContains(response, "2 open, 1 done")

    def test_add_toggle_delete(self):
        self.client.post("/tasks", {"title": "Buy milk"})
        task = Task.objects.get(title="Buy milk")
        self.client.post(f"/tasks/{task.pk}/toggle")
        task.refresh_from_db()
        self.assertTrue(task.done)
        self.client.post(f"/tasks/{task.pk}/delete")
        self.assertFalse(Task.objects.filter(pk=task.pk).exists())

    def test_get_cannot_change_anything(self):
        self.assertEqual(self.client.get("/tasks").status_code, 405)
