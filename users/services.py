import stripe
from config.settings import STRIPE_API_KEY

stripe.api_key = STRIPE_API_KEY


def create_stripe_price(amount, product_id):

    """Создаёт цену в страйпе"""

    price = stripe.Price.create(
        currency="rub",
        unit_amount=amount * 100,
        product=product_id,
    )
    return price


def create_stripe_session(price_id):

    """Создаёт сессию на оплату в страйпе"""

    session = stripe.checkout.Session.create(

        # URL куда пользователь попадёт после успешной оплаты
        success_url="http://localhost:8000/",
        # Что покупает пользователь
        line_items=[
            {"price": price_id, # ID цены в Stripe
             "quantity": 1}     # Количество
        ],
        mode="payment",
    )

    # Возвращаем:
    # id сессии — можно сохранить в БД
    # url — ссылка на страницу оплаты
    return session.get("id"), session.get("url")


def create_stripe_product(payment):
    """Создаёт продукт в Stripe на основе модели Payment"""

    # Определяем название продукта в зависимости от того,
    # что именно оплачивает пользователь — курс или урок
    if payment.paid_course:
        name = payment.paid_course.title
    elif payment.paid_lesson:
        name = payment.paid_lesson.title
    else:
        # Если ни курс ни урок не указаны — ставим дефолтное имя
        name = "Payment"

    # Создаем продукт в Stripe
    product = stripe.Product.create(
        name=name,
    )

    return product
