from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from rest_framework.routers import DefaultRouter
from .views import ExpenseViewSet

router = DefaultRouter()
router.register(r"expenses", ExpenseViewSet, basename="expense")

urlpatterns = router.urls + [
    # JWT login (get access + refresh)
    path("token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    # JWT refresh
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]
