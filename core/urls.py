from django.urls import path
from .views import register, visit_product, create_order, dashboard,generate_coupon

urlpatterns = [
    path('register/', register),
    path('visit/<int:product_id>/', visit_product),
    path('order/', create_order),
    path('dashboard/', dashboard),
    path('coupon/', generate_coupon),
]
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns += [
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]