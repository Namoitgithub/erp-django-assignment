from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from core import urls as core_urls
from rest_framework_simplejwt import views as jwt_views
from django.http import HttpResponse 

def home(request):
    return HttpResponse("ERP Assignment Home Page - Server Running!")

urlpatterns = [
    path("", home, name="home"),
    path('admin/', admin.site.urls),
    path('api/token/', jwt_views.TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', jwt_views.TokenRefreshView.as_view(), name='token_refresh'),
    path('api/', include(core_urls)),
]
