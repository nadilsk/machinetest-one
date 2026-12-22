from django.shortcuts import render
from rest_framework.decorators import api_view
from . models import Category, Food
from rest_framework.response import Response
from .serializers import CategorySerializer, FoodSerializer

# category CRUD
@api_view(['GET'])
def categories(request):
    categories = Category.objects.all()
    serializer = CategorySerializer(categories, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def add_categories(request):
    serializer = CategorySerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)

@api_view(['GET'])
def view_categories(request,id):
    try:
        category = Category.objects.get(id=id)
        serializer = CategorySerializer(category)
        return Response(serializer.data)
    except:
        return Response("No Item Found")

@api_view(['PUT'])
def update_categories(request,id):
    try:
        category = Category.objects.get(id=id)
        serializer = CategorySerializer(data=request.data, instance=category, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
        
    except:
        return Response("No Item Found")


@api_view(['DELETE'])
def delete_categories(request,id):
    try:
        category = Category.objects.get(id=id)
        category.delete()
        return Response("Item Deleted")
    except:
        return Response("No Item Found")

# food CRUD
@api_view(['GET'])
def food(request):
    food = Food.objects.all()
    serializer = FoodSerializer(food, many=True, context={'request': request})
    return Response(serializer.data)

@api_view(['POST'])
def add_food(request):
    serializer = FoodSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)


@api_view(['GET'])
def view_food(request,id):
    try:
        food = Food.objects.get(id=id)
        serializer = FoodSerializer(food)
        return Response(serializer.data)
    except:
        return Response("No Item Found")

@api_view(['PUT'])
def update_food(request,id):
    try:
        food = Food.objects.get(id=id)
        serializer = FoodSerializer(data=request.data, instance=food, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
        
    except:
        return Response("No Item Found")

@api_view(['DELETE'])
def delete_food(request,id):
    try:
        food = Food.objects.get(id=id)
        food.delete()
        return Response("Item Deleted")
    except:
        return Response("No Item Found")