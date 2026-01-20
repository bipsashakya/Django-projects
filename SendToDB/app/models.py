from django.db import models

# Create your models here.
class Student(models.Model):
    firstname = models.CharField(max_length=20)
    lastname = models.CharField(max_length=20)
    number=models.IntegerField()
    password=models.CharField(max_length=20)
    email=models.EmailField()
    address=models.CharField(max_length=100)
    city=models.CharField(max_length=50)
    state=models.CharField(max_length=50)
    zip_code=models.CharField(max_length=10)