from django.db.models import ForeignKey
from rest_framework import serializers
from market.models import Order,Product

class ProductListSerializer(serializers.Serializer):
    id=serializers.IntegerField()
    title = serializers.CharField(max_length=300)
    price=serializers.DecimalField(decimal_places=2,max_digits=10)
    quantity=serializers.IntegerField()



class ProductRetrieveSerializer(serializers.Serializer):
    title=serializers.CharField(max_length=300)
    price=serializers.DecimalField(decimal_places=2,max_digits=10)
    quantity=serializers.IntegerField()

class ProductCreateSerializer(serializers.Serializer):
    title=serializers.CharField(max_length=300)
    price=serializers.DecimalField(decimal_places=2,max_digits=10)
    quantity=serializers.IntegerField()


    def create(self, validated_data):
        return Product.objects.create(**validated_data)


    def update(self, instance, validated_data):
        instance.title=validated_data.get('title',instance.title)
        instance.price=validated_data.get('price',instance.price)
        instance.quantity=validated_data.get('quantity',instance.quantity)
        instance.save()
        return instance

class ProductDeleteSerializer(serializers.Serializer):
    id=serializers.IntegerField()



class OrderCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Order
        fields = [
            'quantity',
        ]

class OrderListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = [
            'id',
            'product',
            'quantity',
        ]



