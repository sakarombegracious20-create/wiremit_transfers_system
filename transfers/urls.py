from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import TransferViewSet,CustomerTransfersView,HealthCheckView

router=DefaultRouter()
router.register(r'transfers',TransferViewSet,basename="transfer")

urlpatterns = router.urls
urlpatterns = [
    path('customers/<int:customer_id>/transfers/', CustomerTransfersView.as_view(),name='customer-transfers'),
    path('health/',HealthCheckView.as_view(),name='health-check')
    
]

urlpatterns+=router.urls