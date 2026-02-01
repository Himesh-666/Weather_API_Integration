from django.shortcuts import render
from django.http import JsonResponse
from django.conf import settings
import requests


def get_weather(request):
    city = request.POST.get('city')

    if not city:
        return render(request,'index.html',
            {"Error":"Only Mention City Name"},
            status=400
        )
    
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={settings.WEATHER_API_KEY}"

    response=requests.get(url)

    if response.status_code != 200:
        return  render(request,'index.html',
            {"City Not Found"},status=400
        )
    
    data= response.json()

    fetch_data={
        "city_name":data["name"],
        "temperature":data["main"]["temp"],
        "humidity":data["main"]["humidity"],
        "weather":data["weather"][0]["main"],
        "windspeed":data["wind"]["speed"]
    }

    return render(request,'index.html',fetch_data)
