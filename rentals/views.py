from rest_framework import viewsets
from .models import Landlord, Building, House, Tenant, RentRecord, Payment
from .serializers import (
    LandlordSerializer,
    BuildingSerializer,
    HouseSerializer,
    TenantSerializer,
    RentRecordSerializer,
    PaymentSerializer,
)


class LandlordViewSet(viewsets.ModelViewSet):
    queryset = Landlord.objects.all()
    serializer_class = LandlordSerializer


class BuildingViewSet(viewsets.ModelViewSet):
    queryset = Building.objects.all()
    serializer_class = BuildingSerializer


class HouseViewSet(viewsets.ModelViewSet):
    queryset = House.objects.all()
    serializer_class = HouseSerializer


class TenantViewSet(viewsets.ModelViewSet):
    queryset = Tenant.objects.all()
    serializer_class = TenantSerializer


class RentRecordViewSet(viewsets.ModelViewSet):
    queryset = RentRecord.objects.all()
    serializer_class = RentRecordSerializer


class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
