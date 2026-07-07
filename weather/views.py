from django.shortcuts import render
from .forms import CityForm
from .services import get_weather
from.models import searchHistory

def home(request):
    weather_data = None
    city = None
    form = CityForm()   
    error=None
    if request.method == "POST":
        form = CityForm(request.POST)

        if form.is_valid():
            city = form.cleaned_data["city"]

            data = get_weather(city)
            print(data)   # Check API response in the terminal

            if data and data.get("cod") == 200:
                searchHistory.objects.create(city=city)
                weather_data = {
                    "city": data["name"],
                    "country": data["sys"]["country"],
                    "temperature": data["main"]["temp"],
                    "feels_like": data["main"]["feels_like"],
                    "humidity": data["main"]["humidity"],
                    "pressure": data["main"]["pressure"],
                    "description": data["weather"][0]["description"],
                    "icon": data["weather"][0]["icon"],
                    "wind": data["wind"]["speed"],
                }
    else:
        error="Please enter a city name."
    history = searchHistory.objects.all()[:5]  

    context = {
        "form": form,
        "city": city,
        "weather_data": weather_data,
        "error": error,
        "history":history
    }

    return render(request, "weather/home.html", context)