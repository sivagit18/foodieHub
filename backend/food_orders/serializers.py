
from rest_framework import serializers
from .models import Order, OrderItem, Restaurant, Food


class RestaurantSerializer(serializers.ModelSerializer):

    image_url = serializers.ImageField(use_url=True, required=False)

    class Meta:
        model = Restaurant
        fields = [
            'id',
            'name',
            'description',
            'image_url',
            'is_active',
        ]


class FoodSerializer(serializers.ModelSerializer):

    restaurant_name = serializers.CharField(
        source='restaurant.name',
        read_only=True
    )

    image_url = serializers.ImageField(use_url=True, required=False)

    class Meta:
        model = Food
        fields = [
            'id',
            'restaurant',
            'restaurant_name',
            'name',
            'description',
            'category',
            'price',
            'image_url',
            'is_available',
        ]

class OrderItemSerializer(serializers.ModelSerializer):

    class Meta:
        model = OrderItem
        fields = [
            'id',
            'food_name',
            'restaurant_name',
            'price',
            'quantity',
        ]


class OrderSerializer(serializers.ModelSerializer):

    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = [
            'id',
            'order_id',
            'full_name',
            'phone',
            'address',
            'city',
            'pincode',
            'subtotal',
            'delivery_fee',
            'total',
            'payment_method',
            'payment_status',
            'status',
            'created_at',
            'items',
        ]

        read_only_fields = [
            'id',
            'order_id',
            'payment_method',
            'payment_status',
            'status',
            'created_at',
        ]
