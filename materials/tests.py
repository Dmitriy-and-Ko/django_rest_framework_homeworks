from django.urls import reverse
from rest_framework.test import APITestCase

from materials.models import Lesson, Course
from users.models import User
from rest_framework import status


class CourseTestCase(APITestCase):

    def setUp(self) -> None:
        self.user = User.objects.create(email="vova_putin@list.ru")
        self.course = Course.objects.create(
            title="Электроте́хника",
            description="область техники, связанная с получением, распределением, преобразованием и использованием электрической энергии, а также с разработкой, эксплуатацией и оптимизацией электронных компонентов, электронных схем и устройств, оборудования и технических систем. Наши уроки https://www.youtube.com/watch?v=9IKzf6Medww&list=PL8uwGGI-Cxq7_82j2kLih6bspk4DkOMec",
            owner=self.user
        )
        self.lesson = Lesson.objects.create(
            title="Что такое электричество?",
            course=self.course,
            owner=self.user)
        self.client.force_authenticate(user=self.user)

    def test_course_retrieve(self):
        url = reverse("materials:course-detail", args=(self.course.pk,))
        response = self.client.get(url)
        data = response.json()
        self.assertEqual(
            response.status_code, status.HTTP_200_OK
        )
        self.assertEqual(
            data.get("title"), self.course.title
        )

    def test_course_create(self):
        url = reverse("materials:course-list")
        data = {
            "title": "Английский для детей",
            "description": "Английский для начинающих позволит изучить английский язык с нуля. https://www.youtube.com/playlist?list=PLQibKLHeEDwLaIuoeVgw-BP3-ExSlRv13"
        }
        response = self.client.post(url, data)
        self.assertEqual(
            response.status_code, status.HTTP_201_CREATED
        )
        self.assertEqual(
            Course.objects.all().count(), 2
        )

    def test_course_update(self):
        url = reverse("materials:course-detail", args=(self.course.pk,))
        data = {
            "title": "Английский для детей",
            "description": "Английский для начинающих позволит изучить английский язык с нуля. https://www.youtube.com/playlist?list=PLQibKLHeEDwLaIuoeVgw-BP3-ExSlRv13"
        }
        response = self.client.patch(url, data)
        data = response.json()
        self.assertEqual(
            response.status_code, status.HTTP_200_OK
        )
        self.assertEqual(
            data.get("title"), "Английский для детей"
        )

    def test_course_delete(self):
        url = reverse("materials:course-detail", args=(self.course.pk,))

        response = self.client.delete(url)
        self.assertEqual(
            response.status_code, status.HTTP_204_NO_CONTENT
        )
        self.assertEqual(
            Course.objects.all().count(), 0
        )

    def test_course_list(self):
        url = reverse("materials:course-list")
        response = self.client.get(url)
        data = response.json()
        result = {
            'count': 1,
            'next': None,
            'previous': None,
            'results':
                [{'id': self.course.pk,
                  'title': self.course.title,
                  'description': self.course.description,
                  'preview': None,
                  'owner': self.user.pk}]}
        self.assertEqual(
            response.status_code, status.HTTP_200_OK
        )
        self.assertEqual(
            data, result
        )



class LessonTestCase(APITestCase):

    def setUp(self) -> None:
        self.user = User.objects.create(email="vova_putin@list.ru")
        self.course = Course.objects.create(
            title="Электроте́хника",
            description="область техники, связанная с получением, распределением, преобразованием и использованием электрической энергии, а также с разработкой, эксплуатацией и оптимизацией электронных компонентов, электронных схем и устройств, оборудования и технических систем. Наши уроки https://www.youtube.com/watch?v=9IKzf6Medww&list=PL8uwGGI-Cxq7_82j2kLih6bspk4DkOMec",
            owner=self.user
        )
        self.lesson = Lesson.objects.create(
            title="Что такое электричество?",
            course=self.course,
            owner=self.user)
        self.client.force_authenticate(user=self.user)

    def test_lesson_retrieve(self):
        url = reverse("materials:lesson-get", args=(self.lesson.pk,))
        response = self.client.get(url)
        data = response.json()
        self.assertEqual(
            response.status_code, status.HTTP_200_OK
        )
        self.assertEqual(
            data.get("title"), self.lesson.title
        )

    def test_lesson_create(self):
        url = reverse("materials:lesson-create")
        data = {
            "title": "Система уравнений",
            "description": "условие, состоящее в одновременном выполнении нескольких уравнений"
        }
        response = self.client.post(url, data)
        self.assertEqual(
            response.status_code, status.HTTP_201_CREATED
        )
        self.assertEqual(
            Lesson.objects.all().count(), 2
        )

    def test_lesson_update(self):
        url = reverse("materials:lesson-update", args=(self.lesson.pk,))
        data = {
            "title": "Система уравнений",
            "description": "условие, состоящее в одновременном выполнении нескольких уравнений"
        }
        response = self.client.patch(url, data)
        data = response.json()
        self.assertEqual(
            response.status_code, status.HTTP_200_OK
        )
        self.assertEqual(
            data.get("title"), "Система уравнений"
        )

    def test_lesson_delete(self):
        url = reverse("materials:lesson-delete", args=(self.lesson.pk,))

        response = self.client.delete(url)
        self.assertEqual(
            response.status_code, status.HTTP_204_NO_CONTENT
        )
        self.assertEqual(
            Lesson.objects.all().count(), 0
        )

    def test_lesson_list(self):
        url = reverse("materials:lesson-list")
        response = self.client.get(url)
        data = response.json()
        result = {
            'count': 1,
            'next': None,
            'previous': None,
            'results':
                [{'id': self.lesson.pk,
                  'title': self.lesson.title,
                  'description': self.lesson.description,
                  'preview': None,
                  'video_url': None,
                  'course': self.course.pk,
                  'owner': self.user.pk}]}
        self.assertEqual(
            response.status_code, status.HTTP_200_OK
        )
        self.assertEqual(
            data, result
        )