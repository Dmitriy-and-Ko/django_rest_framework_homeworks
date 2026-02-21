from config.settings import EMAIL_HOST_USER
from django.core.mail import send_mail
from celery import shared_task

from materials.models import Course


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
            subject=f'Обновление курса {course.title}',
            message=f'В курсе {course.title} появились новые материалы!',
            from_email=EMAIL_HOST_USER,
            recipient_list=[email],
        )