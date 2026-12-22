from django.shortcuts import render
from .models import Category,Food
from .serializer import Categoryserial,Foodserializer
from rest_framework.response import Response
from rest_framework.decorators import api_view 

# Create your views here.
@api_view(['POST'])
def addcatogery(request):
     obj=Categoryserial(data=request.data)
     if obj.is_valid():
          obj.save()
          return Response("saved")
     return Response(obj.error)

@api_view(['GET'])
def allcategory(request):
     x=Category.objects.all()
     obj=Categoryserial(x,many=True)
     json=obj.data
     return Response(json)

@api_view(['GET'])
def singlecategory(request,id):
     x=Category.objects.get(id=id)
     obj=Categoryserial(x,many=False)
     json=obj.data 
     return Response(json)

@api_view(['DELETE'])
def deletecat(request,id):
     x=Category.objects.get(id=id)
     x.delete()
     return Response("deleted")

@api_view(['PUT'])
def updatecategory(request,id):
     x=Category.objects.get(id=id)
     obj=Categoryserial(data=request,instance=x,partial=False)
     if obj.is_valid():
          obj.save()
          return Response("updated")
     return Response(obj.error)


@api_view(['POST'])
def addfood(request):
     obj=Foodserializer(data=request.data)
     if obj.is_valid():
          obj.save()
          return Response("saved")
     return Response(obj.error)

@api_view(['GET'])
def allfood(request):
     x=Food.objects.all()
     obj=Foodserializer(x,many=True)
     json=obj.data
     return Response(json)
@api_view(['GET'])
def singlefood(request,id):
     x=Food.objects.get(id=id)
     obj=Foodserializer(x,many=False)
     json=obj.data 
     return Response(json)

@api_view(['DELETE'])
def deletefood(request,id):
     x=Food.objects.get(id=id)
     x.delete()
     return Response("deleted")

@api_view(['PUT'])
def updatefood(request,id):
     x=Food.objects.get(id=id)
     obj=Foodserializer(data=request,instance=x,partial=False)
     if obj.is_valid():
          obj.save()
          return Response("updated")
     return Response(obj.error)
