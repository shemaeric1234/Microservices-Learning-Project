from services.product_client import call_product_service
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated


class CreateOrderView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            products = call_product_service()
            source = "product-service"
        except Exception:
            products = {"products": []}
            source = "fallback"

        return Response({
            "order": "created",
            "products": products,
            "source": source
        })


class OrderView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            "message": "Secure order data",
            "user": request.user.username,
        })

