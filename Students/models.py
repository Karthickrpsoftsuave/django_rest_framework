from django.db import models
# from SchoolManagement.models import Student
# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100,null=True)
    age = models.IntegerField(null=True)


    def __str__(self):
        return self.name
    
