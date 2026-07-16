from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, TemplateView
from .models import Landlord, Building, House, Tenant, RentRecord, Payment


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'rentals/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['landlord_count'] = Landlord.objects.count()
        context['building_count'] = Building.objects.count()
        context['house_count'] = House.objects.count()
        context['tenant_count'] = Tenant.objects.count()
        context['payment_count'] = Payment.objects.count()
        context['recent_payments'] = Payment.objects.select_related(
            'tenant', 'house__building'
        ).order_by('-payment_date')[:10]
        return context


class LandlordListView(LoginRequiredMixin, ListView):
    model = Landlord
    template_name = 'rentals/landlord_list.html'
    context_object_name = 'landlords'

    def get_queryset(self):
        return Landlord.objects.prefetch_related('buildings')


class LandlordDetailView(LoginRequiredMixin, DetailView):
    model = Landlord
    template_name = 'rentals/landlord_detail.html'
    context_object_name = 'landlord'


class BuildingListView(LoginRequiredMixin, ListView):
    model = Building
    template_name = 'rentals/building_list.html'
    context_object_name = 'buildings'

    def get_queryset(self):
        return Building.objects.select_related('landlord').prefetch_related('houses')


class BuildingDetailView(LoginRequiredMixin, DetailView):
    model = Building
    template_name = 'rentals/building_detail.html'
    context_object_name = 'building'

    def get_queryset(self):
        return Building.objects.select_related('landlord').prefetch_related(
            'houses__tenants', 'houses__rent_records'
        )


class TenantListView(LoginRequiredMixin, ListView):
    model = Tenant
    template_name = 'rentals/tenant_list.html'
    context_object_name = 'tenants'

    def get_queryset(self):
        return Tenant.objects.select_related('house__building')


class TenantDetailView(LoginRequiredMixin, DetailView):
    model = Tenant
    template_name = 'rentals/tenant_detail.html'
    context_object_name = 'tenant'

    def get_queryset(self):
        return Tenant.objects.select_related('house__building').prefetch_related(
            'payments__house__building'
        )


class PaymentListView(LoginRequiredMixin, ListView):
    model = Payment
    template_name = 'rentals/payment_list.html'
    context_object_name = 'payments'

    def get_queryset(self):
        return Payment.objects.select_related(
            'tenant', 'house__building'
        ).order_by('-payment_date')
