from django.shortcuts import render
import requests

def index(request):
    api_key = "798323e2e951ddfb485397d14783cdfd"
    url = "https://api.openweathermap.org/data/2.5/weather?q={}&units=metric&appid={}"

    
    weather_data = {}

    if request.method == "POST":
        city = request.POST.get('city', '')
        if city:
            response = requests.get(url.format(city, api_key))
            if response.status_code == 200:
                data = response.json()
                weather_data = {
                    'country_code': data['sys']['country'],
                    'coordinate': f"{data['coord']['lon']}° Lon, {data['coord']['lat']}° Lat",
                    'temp': f"{data['main']['temp']}°C",
                    'pressure': f"{data['main']['pressure']} hPa",
                    'humidity': f"{data['main']['humidity']}%",
                    'description': data['weather'][0]['description'].capitalize(),
                }
            else:
                weather_data['error'] = "City not found."
        else:
            weather_data['error'] = "Please enter a city."
    
    return render(request, 'dailysky/index.html', weather_data)