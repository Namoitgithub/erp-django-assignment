from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Department, Employee, Project

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id','username','first_name','last_name','email')

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = '__all__'

class EmployeeSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    projects = ProjectSerializer(many=True, read_only=True)

    class Meta:
        model = Employee
        fields = ('id','user','department','role','salary','is_active','projects')
