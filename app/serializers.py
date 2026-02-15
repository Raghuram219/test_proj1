from rest_framework import serializers
from app.models import *

class TeacherSerializer(serializers.ModelSerializer):
    subject_name = serializers.CharField(source = 'subject.name',read_only=True)
    class Meta:
        model = Teacher
        fields = ('id','name','subject','subject_name')

class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = '__all__'

class StudenttCreate(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'


class StudentSerializer(serializers.ModelSerializer):
    subjects = SubjectSerializer(many=True,read_only=True)
    class Meta:
        model = Student
        fields = ('id','subjects')