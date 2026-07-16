from rest_framework.routers import DefaultRouter
from .views import (
    LandlordViewSet,
    BuildingViewSet,
    HouseViewSet,
    TenantViewSet,
    RentRecordViewSet,
    PaymentViewSet,
)

router = DefaultRouter()
router.register(r'landlords', LandlordViewSet)
router.register(r'buildings', BuildingViewSet)
router.register(r'houses', HouseViewSet)
router.register(r'tenants', TenantViewSet)
router.register(r'rent-records', RentRecordViewSet)
router.register(r'payments', PaymentViewSet)

urlpatterns = router.urls
