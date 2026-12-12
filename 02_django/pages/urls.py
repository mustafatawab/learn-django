from django.urls import path
from . import views


urlpatterns = [
    path("hello/", views.home , name="hello"),
    path("" , views.product_list),
    path("<int:id>" , views.product_detail)
]

