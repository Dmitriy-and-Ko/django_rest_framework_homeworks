from rest_framework import serializers
from rest_framework.serializers import SerializerMethodField
from materials.models import Course, Lesson


class CourseSerializer(serializers.ModelSerializer):

    class Meta:
        model = Course
        fields = "__all__"

        """ Поле owner скрываем. Чтобы пользователь не мог его передать вручную"""

        read_only_fields = ("owner",)


class LessonSerializer(serializers.ModelSerializer):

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
        )
