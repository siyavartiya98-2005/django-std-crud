from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.CharField()
    phone_number =models.CharField(max_length=13)
    address =models.CharField(max_length=200,null=True,blank=True)
    photo =models.ImageField(upload_to="students/",null=True,blank=True)