from django.shortcuts import render
from .models import Food,Category
from .serializers import FoodSerializers,CategorySerializers
from rest_framework.response import Response
from rest_framework.decorators import api_view

@api_view(['GET'])
def food_list(request):
    food_obj=Food.objects.all()
    foodserializer_obj=FoodSerializers(food_obj,many=True)
    return Response(foodserializer_obj.data)
