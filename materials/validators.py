import re
from rest_framework.serializers import ValidationError

# вводим константу разрешённых ссылок Youtube
YOU_TUBE_TUPLE = ("youtube.com", "www.youtube.com", "https://www.youtube.com")


class OnlyYoutubeValidator:
    """
    Проверяет, что проверяемые поля модели
    не содержат ссылки на внешние сайты, разрешены только ссылки на youtube
    """

    def __init__(self, field):
        self.field = field

    def __call__(self, value):

        # Если value пустая строка, пропустить валидацию
        if not value:
            return value

        # формируем список всех https ссылок
        url_list = re.findall(r"https?://[^\s]+", value)

        # заводим цикл на полученный список url
        for url in url_list:
            # Изначально считаем, что ссылка запрещена
            is_allowed = False
            # в цикле заводим второй цикл и проверяем каждый домен кортежа YOU_TUBE_TUPLE
            for domen in YOU_TUBE_TUPLE:
                # если домен в списке разрешённых
                if domen in url:
                    is_allowed = True  # ссылка разрешена
                    break  # больше проверять не нужно
                # Если не один домен из кортежа YOU_TUBE_TUPLE не подошёл
                if not is_allowed:
                    raise ValidationError(
                        f"Запрещённая ссылка: {url}. Разрешены только ссылки на youtube.com"
                    )
        # валидация пройдена
        return value
