from rest_framework import serializers
from .models import Landlord, Building, House, Tenant, RentRecord, Payment


class RentRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = RentRecord
        fields = ['id', 'house', 'amount', 'start_date', 'end_date']

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Amount must be greater than zero.")
        return value


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = ['id', 'tenant', 'house', 'amount', 'payment_date', 'payment_method']

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Amount must be greater than zero.")
        return value


class HouseSerializer(serializers.ModelSerializer):
    rent_records = RentRecordSerializer(many=True, read_only=True)
    payments = PaymentSerializer(many=True, read_only=True)

    class Meta:
        model = House
        fields = ['id', 'house_number', 'building', 'rent_records', 'payments']


class BuildingSerializer(serializers.ModelSerializer):
    houses = HouseSerializer(many=True, read_only=True)

    class Meta:
        model = Building
        fields = ['id', 'name', 'address', 'landlord', 'houses']


class LandlordSerializer(serializers.ModelSerializer):
    buildings = BuildingSerializer(many=True, read_only=True)

    class Meta:
        model = Landlord
        fields = ['id', 'name', 'phone', 'email', 'buildings']


class TenantSerializer(serializers.ModelSerializer):
    payments = PaymentSerializer(many=True, read_only=True)

    class Meta:
        model = Tenant
        fields = [
            'id', 'full_name', 'id_number', 'phone', 'email',
            'emergency_contact_name', 'emergency_contact_phone',
            'house', 'payments',
        ]
