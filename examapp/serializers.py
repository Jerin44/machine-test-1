from rest_framework import serializers
from .models import Food,Category

class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields="__all__"

class FoodSerializers(serializers.ModelSerializer):
    class Meta:
        model=Food
        fields="__all__"
