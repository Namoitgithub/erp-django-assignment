from django.urls import path, include
from rest_framework import routers
from .views import DepartmentViewSet, EmployeeViewSet, ProjectViewSet

router = routers.DefaultRouter()
router.register(r'departments', DepartmentViewSet)
router.register(r'employees', EmployeeViewSet)
router.register(r'projects', ProjectViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
