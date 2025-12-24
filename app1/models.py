from django.db import models

# Create your models here.
class Student_registration(models.Model):
    Name=models.CharField(max_length=20)
    Email=models.EmailField(max_length=25)
    Mobile=models.IntegerField()
    Gender=models.CharField(max_length=10)
    Course=models.CharField(max_length=20)
    Address=models.CharField(max_length=100)
    