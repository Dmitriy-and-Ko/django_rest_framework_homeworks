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

