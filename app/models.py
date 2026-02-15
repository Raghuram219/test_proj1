from django.db import models
from django.contrib.auth.models import AbstractUser

class Teacher(models.Model):
    name = models.CharField(max_length=100,default=None,null=True,blank=True)
    subject = models.ForeignKey('Subject', on_delete=models.CASCADE,related_name = 'teachersubject')
    def __str__(self):
        return str(self.id)

class Subject(models.Model):
    name = models.CharField(max_length=100,default=None,null=True,blank=True)
    total_marks = models.IntegerField(default=0,null=True,blank=True) 
    def __str__(self):
        return str(self.id)

class Student(models.Model):
    name = models.CharField(max_length=100,default=None,null=True,blank=True)
    subjects = models.ManyToManyField('Subject',related_name='student_subjects')
    def __str__(self):
        return str(self.id)
    
class User(AbstractUser):
    email = models.EmailField(unique = True)
    first_name = models.CharField(max_length=20,default=None,null=True,blank=True)
    def __str__(self):
        return str(self.id)