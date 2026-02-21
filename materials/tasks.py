from datetime import timedelta

from django.utils import timezone

from config.settings import EMAIL_HOST_USER
from django.core.mail import send_mail
from celery import shared_task

from materials.models import Course
from django.contrib.auth import get_user_model


@shared_task
def send_course_update_information(course_id):
    """
    Асинхронно отправляем письма всем подписанным пользователям на курс
    """

    # получаем экземпляр курса по переданному в функцию значению course_id
    course = Course.objects.get(id=course_id)

    # формируем список email адресов пользователей подписанных на курс
    subscribers = []
    for sub in course.subscriptions.all():
        subscribers.append(sub.user.email)

    # отправляем письма подписчикам
    for email in subscribers:
        send_mail(
            subject=f"Обновление курса {course.title}",
            message=f"В курсе {course.title} появились новые материалы!",
            from_email=EMAIL_HOST_USER,
            recipient_list=[email],
        )


User = get_user_model()
"""Используем get_user_model(), чтобы задача корректно работала с кастомной моделью пользователя, 
указанной в AUTH_USER_MODEL."""


@shared_task
def deactivate_inactive_users():
    """Блокирует пользователей, которые не заходили более 30 дней."""

    # получаем текущую дату и время с учётом настроек Django
    now = timezone.now()

    # вычисляем дату и время 30 дней назад от текущего момента.
    month_ago = now - timedelta(days=30)

    # Находим всех активных пользователей, которые заходили более 30 дней назад.
    users = User.objects.filter(is_active=True, last_login__lt=month_ago)
    # Блокируем неактивных пользователей
    count = users.update(is_active=False)
    return f"{count} users deactivated"
