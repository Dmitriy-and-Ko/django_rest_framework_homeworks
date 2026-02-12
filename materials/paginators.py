from rest_framework.pagination import PageNumberPagination

"""Пагинатор для вывода уроков"""

class LessonPaginator(PageNumberPagination):
    page_size = 2