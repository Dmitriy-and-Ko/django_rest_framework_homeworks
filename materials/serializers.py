from rest_framework import serializers
from rest_framework.serializers import SerializerMethodField
from materials.models import Course, Lesson, Subscription
from materials.validators import OnlyYoutubeValidator


class CourseSerializer(serializers.ModelSerializer):
    # Поля title и description проверяем валидатором OnlyYoutubeValidator
    title = serializers.CharField(validators=[OnlyYoutubeValidator(field='title')])
    description = serializers.CharField(validators=[OnlyYoutubeValidator(field='description')])

    # вычисляем значение подписки на курс
    is_subscribed = SerializerMethodField()


    class Meta:
        model = Course
        fields = "__all__"


        """ Поле owner скрываем. Чтобы пользователь не мог его передать вручную"""

        read_only_fields = ("owner",)


    def get_is_subscribed(self, obj):
        """
            Метод вычисляет, подписан ли текущий пользователь на данный курс.

            Аргументы:
                obj: экземпляр модели Course (один курс, который сериализуется)

            Возвращает:
                True, если подписка существует
                False, если подписки нет или пользователь не авторизован
            """

        # -------------------------------
        # 1. Получаем объект запроса
        # -------------------------------
        # context — это словарь, который передаётся в сериализатор при его создании.
        # Обычно содержит request, view и format.
        # self.context.get("request") безопасно вернёт None, если request не передан

        request = self.context.get("request")

        # -------------------------------
        # 2. Проверяем авторизацию пользователя
        # -------------------------------
        # Если request не передан или пользователь гость (AnonymousUser),
        # подписки быть не может, поэтому сразу возвращаем False

        if not request or request.user.is_anonymous:
            return False

        # -------------------------------
        # 3. Проверяем существование подписки
        # -------------------------------
        # Subscription.objects.filter(...) создаёт QuerySet с фильтром по двум условиям:
        # 1) user = текущий пользователь
        # 2) course = текущий курс (obj)
        #
        # .exists() возвращает True, если хотя бы одна запись найдена, иначе False
        #
        # Таким образом, результат True означает, что пользователь подписан на курс,
        # а False — что подписки нет

        return Subscription.objects.filter(
            user=request.user,
            course=obj
        ).exists()


class LessonSerializer(serializers.ModelSerializer):
    # Поля title и description проверяем валидатором OnlyYoutubeValidator
    title = serializers.CharField(validators=[OnlyYoutubeValidator(field='title')])
    description = serializers.CharField(validators=[OnlyYoutubeValidator(field='description')])

    class Meta:
        model = Lesson
        fields = "__all__"


        """ Поле owner скрываем. Чтобы пользователь не мог его передать вручную"""

        read_only_fields = ("owner",)


"""Сериализатор урока для вывода внутри курса"""

class LessonInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ("id", "title", "description")


class CourseDetailSerializer(serializers.ModelSerializer):
    lessons_count_in_course = SerializerMethodField()
    lessons_in_course = SerializerMethodField()
    is_subscribed = SerializerMethodField()

    def get_is_subscribed(self, obj):
        request = self.context.get("request")
        if not request or request.user.is_anonymous:
            return False

        return Subscription.objects.filter(
            user=request.user,
            course=obj
        ).exists()

    def get_lessons_count_in_course(self, course):

        """Считает количество уроков в курсе"""

        return course.lessons.count()

    def get_lessons_in_course(self, course):

        """Метод возвращает список уроков в курсе"""

        lessons = course.lessons.all()
        return LessonInfoSerializer(lessons, many=True).data

    class Meta:
        model = Course
        fields = (
            "id",
            "title",
            "description",
            "lessons_count_in_course",
            "lessons_in_course",
            "is_subscribed",
        )


"""Сериализатор для подписки"""

class SubscriptionSerializer(serializers.ModelSerializer):

    class Meta:
        model = Subscription
        fields = "__all__"