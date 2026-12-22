
from django.urls import path
from .views import test_permission

urlpatterns = [
    path('test-permission/', test_permission, name='test_permission'),
]
