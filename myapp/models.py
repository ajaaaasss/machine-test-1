from django.db import models

# Create your models here.
class Category(models.Model):
    type=models.CharField(max_length=100)
    
class Food(models.Model):
    name=models.CharField(max_length=100)
    price=models.IntegerField()
    type=models.ForeignKey(Category,on_delete=models.CASCADE)


    
