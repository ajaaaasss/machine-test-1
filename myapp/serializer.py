from rest_framework import serializer
from .models import Category,Food

class Categoryserial(serializer.Modelserializer):
    class Meta:
        model=Category
        field='__all__'

class Foodserializer(serializer.Modelserializer):
    class Meta:
        model=Food
        field='__all__'