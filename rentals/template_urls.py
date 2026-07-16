from django.urls import path
from .template_views import (
    DashboardView,
    LandlordListView,
    LandlordDetailView,
    BuildingListView,
    BuildingDetailView,
    TenantListView,
    TenantDetailView,
    PaymentListView,
)

urlpatterns = [
    path('', DashboardView.as_view(), name='dashboard'),
    path('landlords/', LandlordListView.as_view(), name='landlord_list'),
    path('landlords/<int:pk>/', LandlordDetailView.as_view(), name='landlord_detail'),
    path('buildings/', BuildingListView.as_view(), name='building_list'),
    path('buildings/<int:pk>/', BuildingDetailView.as_view(), name='building_detail'),
    path('tenants/', TenantListView.as_view(), name='tenant_list'),
    path('tenants/<int:pk>/', TenantDetailView.as_view(), name='tenant_detail'),
    path('payments/', PaymentListView.as_view(), name='payment_list'),
]
