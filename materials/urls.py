from django.urls import path
from rest_framework.routers import SimpleRouter

from materials.apps import MaterialsConfig

from materials.views import CourseViewSet, SubscriptionToggleAPIView
from materials.views import (
    LessonCreateAPIView,
    LessonListAPIView,
    LessonRetrieveAPIView,
    LessonUpdateAPIView,
    LessonDestroyAPIView,
)

app_name = MaterialsConfig.name


router = SimpleRouter()
router.register("", CourseViewSet)

urlpatterns = [
    path("lessons/create/", LessonCreateAPIView.as_view(), name="lesson-create"),
    path("lessons/", LessonListAPIView.as_view(), name="lesson-list"),
    path("lessons/<int:pk>/", LessonRetrieveAPIView.as_view(), name="lesson-get"),
    path(
        "lessons/update/<int:pk>/", LessonUpdateAPIView.as_view(), name="lesson-update"
    ),
    path(
        "lessons/delete/<int:pk>/", LessonDestroyAPIView.as_view(), name="lesson-delete"
    ),
    # path(
    #     "subscription/create/", SubscriptionCreateAPIView.as_view(), name="subscription-create"
    # ),
    # path(
    #     "subscription/", SubscriptionListAPIView.as_view(), name="subscription-list"
    # ),
    # path(
    #     "subscription/<int:pk>/", SubscriptionRetrieveAPIView.as_view(), name="subscription-get"
    # ),
    # path(
    #     "subscription/update/<int:pk>/", SubscriptionUpdateAPIView.as_view(), name="subscription-update"
    # ),
    # path(
    #     "subscription/delete/<int:pk>/", SubscriptionDestroyAPIView.as_view(), name="subscription-delete"
    # ),
    path("subscription/toggle/", SubscriptionToggleAPIView.as_view(), name="subscription-toggle",)
]

urlpatterns += router.urls
