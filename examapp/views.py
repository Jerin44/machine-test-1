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

@api_view(['PUT'])
def update_food(request,id):
    food_obj=Food.objects.get(id=id)
    serializer_obj=FoodSerializers(data=request.data,instance=food_obj,partial=True)
    if serializer_obj.is_valid():
        serializer_obj.save()
        return Response("updated")
    return Response(serializer_obj.errors)

@api_view(['GET'])
def food_details(request,id):
    data=Food.objects.get(id=id)
    foodserializers_obj=FoodSerializers(data,many=False)
    json_obj=foodserializers_obj.data
    return Response(json_obj)


@api_view(['GET'])
def category_list(request):
    category_obj=Category.objects.all()
    serializer_obj=CategorySerializers(category_obj,many=True)
    return Response(serializer_obj.data)

@api_view(['POST'])
def add_category(request):
    categoryserializer=CategorySerializers(data=request.data)
    if categoryserializer.is_valid():
        categoryserializer.save()
        return Response("category saved")
    return Response(categoryserializer.errors)

@api_view(['PUT'])
def update_category(request,id):
    category_obj=Category.objects.get(id=id)
    serializer_obj=CategorySerializers(data=request.data,instance=category_obj,partial=True)
    if serializer_obj.is_valid():
        serializer_obj.save()
        return Response("updated")
    return Response(serializer_obj.errors)