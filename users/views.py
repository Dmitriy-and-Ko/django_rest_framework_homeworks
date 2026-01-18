from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from users.models import Payment
from users.serializers import PaymentSerializer
from rest_framework import viewsets

# Create your views here.

class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer

    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ("paid_course", "paid_lesson", "payment_method")
    ordering_fields = ("payment_date",)
