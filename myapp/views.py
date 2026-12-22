from django.shortcuts import render
from .models import Category,Food
from .serializer import Categoryserial,Foodserializer
from rest_framework.response import Response
from rest_framework.decoratores import api_view 

# Create your views here.
def addcatogery(request):
     obj=Categoryserial(data=request.data)
     if obj.is_valid():
          obj.save()
          return Response("saved")
     return Response(obj.error)

def allcategory(request):
     x=Category.objects.all()
     obj=Categoryserial(x,many=True)
     return Response(obj.data)