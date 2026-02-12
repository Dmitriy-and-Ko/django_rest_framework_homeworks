from rest_framework.pagination import PageNumberPagination

"""Пагинатор для вывода уроков и курсов"""

class CustomPaginator(PageNumberPagination):
    page_size = 5
    page_size_query_param = 'page_size'
    max_page_size = 40


