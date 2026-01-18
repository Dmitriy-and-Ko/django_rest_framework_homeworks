from rest_framework import serializers
from rest_framework.serializers import SerializerMethodField
from materials.models import Course, Lesson


class CourseSerializer(serializers.ModelSerializer):

    class Meta:
        model = Course
        fields = "__all__"


class LessonSerializer(serializers.ModelSerializer):

    class Meta:
        model = Lesson
        fields = "__all__"

class CourseDetailSerializer(serializers.ModelSerializer):
    lessons_count_in_course = SerializerMethodField()

    def get_lessons_count_in_course(self, course):
        return course.lessons.count()

    class Meta:
        model = Course
        fields = ("title", "description", "lessons_count_in_course")





