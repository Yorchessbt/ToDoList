from django.urls import path
from rest_framework import routers
from .api import TasksViewset

router = routers.DefaultRouter()

router.register('api/tasks', TasksViewset, 'tasks')

urlpatterns = router.urls