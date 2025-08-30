from rest_framework import viewsets, filters
from django.contrib.auth.models import User
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from .models import Department, Employee, Project
from .serializers import DepartmentSerializer, EmployeeSerializer, ProjectSerializer, UserSerializer
from .permissions import IsAdminOrManagerOrSelf
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Sum

class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [IsAuthenticated, IsAdminOrManagerOrSelf]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name']

class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated, IsAdminOrManagerOrSelf]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name']

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.select_related('user','department').prefetch_related('projects').all()
    serializer_class = EmployeeSerializer
    permission_classes = [IsAuthenticated, IsAdminOrManagerOrSelf]
    filter_backends = [filters.SearchFilter]
    search_fields = ['user__username','user__first_name','user__last_name']

    @action(detail=False, methods=['get'])
    def by_department(self, request):
        # Employees by department
        data = {}
        for dept in Department.objects.all():
            emps = Employee.objects.filter(department=dept)
            data[dept.name] = [e.user.get_full_name() or e.user.username for e in emps]
        return Response(data)

    @action(detail=False, methods=['get'])
    def salary_by_department(self, request):
        # Salary cost per department
        qs = Employee.objects.values('department__name').annotate(total=Sum('salary'))
        result = {item['department__name'] or 'Unassigned': item['total'] for item in qs}
        return Response(result)
