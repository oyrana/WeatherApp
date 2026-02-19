import json

import requests
from django.conf import settings
from django.shortcuts import render


def weather(request):
    if request.method == "POST":
        city = request.POST["city"]
        #change the source link with you own open weather map api 
        source = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={settings.OPENWEATHER_API_KEY}"
        response = requests.get(source.format(city))
        list_of_data = response.json()

        data = {
            "country_code": str(list_of_data["sys"]["country"]),
            "coordinate": str(list_of_data["coord"]["lon"])
            + ", "
            + str(list_of_data["coord"]["lat"]),
            "temp": round(list_of_data["main"]["temp"] - 273.15, 2),
            "humidity": str(list_of_data["main"]["humidity"]),
        }
    else:
        data = {}

    return render(request, "weather.html", data)
