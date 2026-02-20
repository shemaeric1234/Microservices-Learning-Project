from django.shortcuts import render

# Create your views here.
from .events import publish_order_created
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Order
from .serializers import OrdersSerializer
from .events import publish_order_created

class OrderView(APIView):
    def get(self, request):
        orders = Order.objects.all()
        serializer = OrdersSerializer(orders, many=True)
        return Response({"message": "Order list","data":  serializer.data})
class CreateOrderView(APIView):
    def post(self, request):
        data = request.data

        serializer = OrdersSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            
            # publish event
            publish_order_created(data)

            return Response(
                {"message": "Order created"},
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
       

