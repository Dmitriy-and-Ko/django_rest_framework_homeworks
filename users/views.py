from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from rest_framework.permissions import AllowAny, IsAuthenticated

from users.models import Payment, User
from users.serializers import PaymentSerializer, UserSerializer
from rest_framework import viewsets
from rest_framework.generics import CreateAPIView

from users.services import create_stripe_price, create_stripe_session, create_stripe_product


# Create your views here.


class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer

    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ("paid_course", "paid_lesson", "payment_method")
    ordering_fields = ("payment_date",)


class UserCreateAPIView(CreateAPIView):
    serializer_class = UserSerializer
    queryset = User.objects.all()
    permission_classes = (AllowAny,)

    def perform_create(self, serializer):
        user = serializer.save(is_active=True)
        user.set_password(user.password)
        user.save()


class PaymentCreateAPIView(CreateAPIView):


    serializer_class = PaymentSerializer
    queryset = Payment.objects.all()

    def perform_create(self, serializer):
        """
                   Переопределяем создание объекта Payment.

                   Здесь:
                   1. Создаём запись платежа в БД
                   2. Создаём продукт в Stripe
                   3. Создаём цену
                   4. Создаём Checkout Session (ссылку на оплату)
                   5. Сохраняем session_id и ссылку на оплату

                   """
        # Создаём платеж, автоматически подставляя текущего пользователя
        payment = serializer.save(user=self.request.user)

        # Создаём продукт в Stripe (курс или урок)
        product = create_stripe_product(payment)

        # Создаём цену для продукта
        # payment.amount — сумма в рублях
        # product["id"] — ID продукта в Stripe
        price = create_stripe_price(payment.amount, product["id"])

        # Создаём checkout session (страницу оплаты)
        session_id, payment_link = create_stripe_session(price["id"])

        # Сохраняем данные Stripe в модель Payment
        payment.session_id = session_id
        payment.link = payment_link
        payment.save()

