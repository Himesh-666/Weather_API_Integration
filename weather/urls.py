from django.urls import path,include
from .views import *

urlpatterns = [
    path('weather/',get_weather,name="get_weather")
]
