from rest_framework import viewsets, generics
from rest_framework.generics import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from materials.tasks import send_course_update_information
from users.permissions import IsModer, IsOwner
from .models import Course, Lesson, Subscription
from .paginators import CustomPaginator
from .serializers import (
    CourseSerializer,
    LessonSerializer,
    CourseDetailSerializer,
    SubscriptionSerializer,
)
from rest_framework.views import APIView


# Create your views here.
class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    filterset_fields = ("title",)
    pagination_class = CustomPaginator

    def get_serializer_class(self):
        if self.action == "retrieve":  # Если запрос по 1 объекту
            return CourseDetailSerializer
        return CourseSerializer  # Если запрос по всем объектам

    def get_permissions(self):
        if self.action == "create":
            self.permission_classes = (~IsModer,)
        elif self.action in ["update", "retrieve"]:
            self.permission_classes = (IsModer | IsOwner,)
        elif self.action == "destroy":
            self.permission_classes = (~IsModer | IsOwner,)
        return super().get_permissions()

    """Автоматически определяем владельца курса и заполняем поле owner в модели Lesson"""

    def perform_create(self, serializer):
        return serializer.save(owner=self.request.user)

    def get_queryset(self):
        """
        Возвращает список курсов для текущего пользователя.
        Модератор видит все курсы, обычный пользователь — только свои.
        """
        user = self.request.user  # Текущий пользователь, который делает запрос

        # Если пользователь модератор, возвращаем все курсы
        if user.groups.filter(name="moders").exists():
            return Course.objects.all()

        # Иначе — фильтруем по владельцу
        return Course.objects.filter(owner=user)

    def perform_update(self, serializer):
        """Метод perform_update осуществляет отправку писем об обновлении курса подписчикам"""

        # Сохраняем изменения в базе данных
        course = serializer.save()

        # Асинхронно отправляем письмо подписчику
        send_course_update_information.delay(course.id)
        return course


class LessonCreateAPIView(generics.CreateAPIView):
    serializer_class = LessonSerializer
    queryset = Lesson.objects.all()
    permission_classes = (~IsModer, IsAuthenticated)

    """Автоматически определяем владельца урока и заполняем поле owner в модели Lesson"""

    def perform_create(self, serializer):
        return serializer.save(owner=self.request.user)


"""Показывает список уроков"""


class LessonListAPIView(generics.ListAPIView):
    serializer_class = LessonSerializer
    queryset = Lesson.objects.all()
    pagination_class = CustomPaginator

    def get_queryset(self):
        # Получаем текущего пользователя, который делает запрос
        user = self.request.user

        # Проверяем, состоит ли пользователь в группе "moders" (модераторы)
        # Если да, то возвращаем все уроки без фильтрации
        if user.groups.filter(name="moders").exists():
            return Lesson.objects.all()  # Модератор видит все уроки

        # Если пользователь не модератор, возвращаем только те уроки,
        # где он является владельцем (owner = текущий пользователь)
        return Lesson.objects.filter(
            owner=user
        )  # Обычный пользователь видит только свои уроки


"""Показывает один урок"""


class LessonRetrieveAPIView(generics.RetrieveAPIView):
    serializer_class = LessonSerializer
    queryset = Lesson.objects.all()
    permission_classes = (IsAuthenticated, IsModer | IsOwner)

    """Метод get_queryset пороверяет состоит ли пользаватель в группе модераторов, если да, то возвращаем все уроки
    если нет, то только собстветтые уроки пользавателя"""

    def get_queryset(self):
        # Получаем текущего пользователя, который делает запрос
        user = self.request.user

        # Проверяем, состоит ли пользователь в группе "moders" (модераторы)
        # Если да, то возвращаем все уроки без фильтрации
        # exists() - Метод QuerySet, который проверяет, есть ли хотя бы одна запись
        if user.groups.filter(name="moders").exists():
            return Lesson.objects.all()  # Модератор видит все уроки

        # Если пользователь не модератор, возвращаем только его урок,
        # где он является владельцем (owner = текущий пользователь)
        return Lesson.objects.filter(
            owner=user
        )  # Обычный пользователь видит только свой урок


"""Нужен, для обновления, редактирования урока"""


class LessonUpdateAPIView(generics.UpdateAPIView):
    serializer_class = LessonSerializer
    queryset = Lesson.objects.all()
    permission_classes = (IsAuthenticated, IsModer | IsOwner)

    def get_queryset(self):
        # Получаем текущего пользователя, который делает запрос
        user = self.request.user

        # Проверяем, состоит ли пользователь в группе "moders" (модераторы)
        # Если да, то возвращаем все уроки без фильтрации
        if user.groups.filter(name="moders").exists():
            return Lesson.objects.all()  # Модератор видит все уроки

        # Если пользователь не модератор, возвращаем только те уроки,
        # где он является владельцем (owner = текущий пользователь)
        return Lesson.objects.filter(
            owner=user
        )  # Обычный пользователь видит только свои уроки


"""Нужен, для удаления урока"""


class LessonDestroyAPIView(generics.DestroyAPIView):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    permission_classes = (IsAuthenticated, IsOwner | ~IsModer)

    def get_queryset(self):
        # Получаем текущего пользователя, который делает запрос
        user = self.request.user

        # Проверяем, состоит ли пользователь в группе "moders" (модераторы)
        # Если да, то возвращаем все уроки без фильтрации
        if user.groups.filter(name="moders").exists():
            return Lesson.objects.all()  # Модератор видит все уроки

        # Если пользователь не модератор, возвращаем только те уроки,
        # где он является владельцем (owner = текущий пользователь)
        return Lesson.objects.filter(
            owner=user
        )  # Обычный пользователь видит только свои уроки


class SubscriptionToggleAPIView(APIView):
    # Доступ только для авторизованных пользователей
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):

        # Получаем текущего пользователя из запроса
        user = request.user
        # Получаем id курса из тела запроса (request.data)
        course_id = request.data.get("course")

        # Проверяем, существует ли курс с таким id
        # Если нет — вернётся ошибка 404
        course_item = get_object_or_404(Course, id=course_id)

        # Ищем подписку
        subs_item = Subscription.objects.filter(user=user, course=course_item)

        # Если есть — удаляем
        if subs_item.exists():
            subs_item.delete()
            message = "подписка удалена"

        # Если нет — создаём
        else:
            Subscription.objects.create(user=user, course=course_item)
            message = "подписка добавлена"

        # Возвращаем ответ с сообщением
        return Response({"message": message})
