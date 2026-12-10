from django.urls import path
from . import views


urlpatterns = [
    path("hello/" , views.say_hello),
    path("base_testing/" , views.base_testing)
]