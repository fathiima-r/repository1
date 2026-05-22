from django.db import models

# Create your models here.


class Student(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()
    course=models.CharField(max_length=100)
    def __str__(self):
        return self.name
    
class Employee(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField(max_length=2)
    phone=models.IntegerField(max_length=12)
    email=models.CharField(max_length=100)
    experience=models.IntegerField(max_length=2)
    department=models.CharField(max_length=100)
    def __str__(self):
        return self.name