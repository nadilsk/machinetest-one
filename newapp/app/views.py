from django.shortcuts import render
from rest_framework.decorators import api_view
from . models import Category
from rest_framework.response import Response
from .serializers import CategorySerializer
# Create your views here.
@api_view(['GET'])
def categories(request):
    categories = Category.objects.all()
    serializer = CategorySerializer(categories, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def add_categories(request):
    serializer = CategorySerializer(data=request.data, many=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)