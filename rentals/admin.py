from django.contrib import admin
from .models import Landlord, Building, House, Tenant, RentRecord, Payment


@admin.register(Landlord)
class LandlordAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'phone', 'email')
    search_fields = ('name', 'email')


@admin.register(Building)
class BuildingAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'address', 'landlord')
    list_filter = ('landlord',)
    search_fields = ('name', 'address')


@admin.register(House)
class HouseAdmin(admin.ModelAdmin):
    list_display = ('id', 'house_number', 'building')
    list_filter = ('building',)


@admin.register(Tenant)
class TenantAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'id_number', 'phone', 'house')
    search_fields = ('full_name', 'id_number')
    list_filter = ('house__building',)


@admin.register(RentRecord)
class RentRecordAdmin(admin.ModelAdmin):
    list_display = ('id', 'house', 'amount', 'start_date', 'end_date')
    list_filter = ('house__building',)


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'tenant', 'house', 'amount', 'payment_date', 'payment_method')
    list_filter = ('payment_method', 'house__building')
    search_fields = ('tenant__full_name',)
