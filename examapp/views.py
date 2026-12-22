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

@api_view(['POST'])
def add_food(request):
    print(request.data)
    serializer_obj=FoodSerializers(data=request.data)
    if serializer_obj.is_valid():
        serializer_obj.save()
        return Response("food added")
    return Response(serializer_obj.errors)
