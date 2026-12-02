from rest_framework import serializers

from . models import Product

# class ChoiceSerializer(serializers.ModelSerializer):

#     electronics = 'Electronics','Electronics'

#     non_electronics = 'Non Electronics', 'Non Electronics'

class ProductSerializer(serializers.ModelSerializer):

    class Meta:

        model = Product

        fields = "__all__"