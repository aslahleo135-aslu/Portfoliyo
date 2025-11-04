from django.db import models

# Create your models here.
class managment(models.Model):  
    Name=models.CharField(max_length=50)  
    Department = models.CharField(max_length=50)  
    Salary= models.IntegerField(default=100) 