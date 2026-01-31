from django.core.serializers import serialize
from django.shortcuts import render, get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView

from market.models import Product, Order
from market.serializers import ProductCreateSerializer, ProductListSerializer, ProductRetrieveSerializer, \
    OrderCreateSerializer, OrderListSerializer


class ProductCreateApiView(APIView):
    def post(self, request):
        serializer=ProductCreateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductListApiView(APIView):
    def get(self,request):
        products = Product.objects.all()
        serializer = ProductListSerializer(products, many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)


class ProductRetrieveApiView(APIView):
    def get(self,request,pk):
        products = Product.objects.get(pk=pk)
        serializer = ProductRetrieveSerializer(products)
        return Response(serializer.data,status=status.HTTP_200_OK)

class ProductDeleteApiView(APIView):
    def delete(self,request,pk):
        products = Product.objects.get(pk=pk)
        products.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# class OrderCreateApiView(APIView):
#     def post(self, request,pk):
#
#         product=Product.objects.get(pk=pk)
#         serializer=OrderCreateSerializer(data=request.data)
#         if serializer.is_valid(raise_exception=True):
#             quantity=serializer.data.get('quantity')
#             if quantity>product.quantity:
#                 return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#             product.quantity=product.quantity-quantity
#             product.save()
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         else:
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class OrderCreateApiView(APIView):
    def post(self, request, pk):

        product = Product.objects.get(pk=pk)
        serializer = OrderCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        quantity = serializer.validated_data.get('quantity')  # ✅ TO‘G‘RI

        if quantity > product.quantity:
            return Response(
                {"error": "Yetarli mahsulot yo‘q"},
                status=status.HTTP_400_BAD_REQUEST
            )

        product.quantity -= quantity
        product.save()

        serializer.save(product=product)  # agar FK bo‘lsa
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class OrderListApiView(APIView):
    def get(self,request):
        orders = Order.objects.all()
        serializer = OrderListSerializer(orders, many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)



@api_view(['GET','POST'])
def product_list_create_view(request):
    if request.method == 'GET':
        products=Product.objects.all()
        serializer=ProductListSerializer(products, many=True)
        return Response(serializer.data,status=200)
    elif request.method == 'POST':
        serializer=ProductCreateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','PUT','PATCH','DELETE'])
def product_detail_view(request,pk):
    product=get_object_or_404(Product, pk=pk)

    if request.method == 'GET':
        serializer=ProductRetrieveSerializer(product)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer=ProductCreateSerializer(product,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'PATCH':
        serializer=ProductCreateSerializer(product,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        product.delete()
        return Response({"message":"Maxsulot o'chirildi"},status=status.HTTP_204_NO_CONTENT)


