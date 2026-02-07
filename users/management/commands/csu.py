from django.core.management import BaseCommand

from users.models import User


class Command(BaseCommand):
    """
        Кастомная команда для создания суперпользователя (админа)
        Запуск: python manage.py csu
        """
    def handle(self, *args, **options):

        # Создаем пользователя с email
        # Пока пользователь создается без пароля и без прав
        user = User.objects.create(email="admin@her.pro")

        # Разрешаем вход в админку Django
        user.is_staff = True

        # Активируем пользователя (иначе он не сможет войти)
        user.is_active = True

        # Даем полные права (обходит все permissions)
        user.is_superuser = True

        # Устанавливаем пароль с хешированием (безопасно)
        # Нельзя писать user.password = "123qwe"
        user.set_password("123qwe")

        # Сохраняем изменения в базе данных
        user.save()
