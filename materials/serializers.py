from rest_framework import serializers
from rest_framework.serializers import SerializerMethodField
from materials.models import Course, Lesson, Subscription
from materials.validators import OnlyYoutubeValidator


class CourseSerializer(serializers.ModelSerializer):
    # Поля title и description проверяем валидатором OnlyYoutubeValidator
    title = serializers.CharField(validators=[OnlyYoutubeValidator(field='title')])
    description = serializers.CharField(validators=[OnlyYoutubeValidator(field='description')])

    is_subscribed = SerializerMethodField()


    class Meta:
        model = Course
        fields = "__all__"


        """ Поле owner скрываем. Чтобы пользователь не мог его передать вручную"""

        read_only_fields = ("owner",)

    def get_is_subscribed(self, obj):
        request = self.context.get("request")
        if not request or request.user.is_anonymous:
            return False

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
        return course.lessons.count()

    def get_lessons_in_course(self, course):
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