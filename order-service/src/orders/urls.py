from django.urls import path
from .views import CreateOrderView,OrderView

urlpatterns = [
    path('orders/', CreateOrderView.as_view(), name='create-order'),
    path("orders-view/", OrderView.as_view(), name="orders"),
]
