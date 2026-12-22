from rest_framework import serializers
from .models import Food,Category

class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields="__all__"

class FoodSerializers(serializers.ModelSerializer):

    category=CategorySerializers(
        source="category_set",
        many=True,
        read_only=True
    )
    class Meta:
        model=Food
        fields=['id','food_name','price','quantity','category_name']
