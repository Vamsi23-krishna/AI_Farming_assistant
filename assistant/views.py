from django.shortcuts import render
from ..ml_model import predict_crop
from ..disease_detection_cnn import predict_disease
from ..weather_api import WeatherAPI, generate_farming_advice
import os 
from django.conf import settings
# Create your views here.
def home(request):
    return render(request, 'assistant/home.html')


def dashboard(request):
    return render(request, 'assistant/dashboard.html')


def crop(request):

    result = None

    if request.method == "POST":

        n = float(request.POST.get("n"))
        p = float(request.POST.get("p"))
        k = float(request.POST.get("k"))
        temperature = float(request.POST.get("temperature"))
        humidity = float(request.POST.get("humidity"))
        ph = float(request.POST.get("ph"))
        rainfall = float(request.POST.get("rainfall"))

        result = predict_crop(n, p, k, temperature, humidity, ph, rainfall)

    return render(request, "assistant/crop.html", {"result": result})

def disease(request):

    disease_result = None

    if request.method == "POST":

        image = request.FILES.get("image")

        file_path = os.path.join(settings.MEDIA_ROOT, image.name)

        with open(file_path, "wb+") as f:
            for chunk in image.chunks():
                f.write(chunk)

        disease_result = predict_disease(file_path)

    return render(request, "assistant/disease.html", {"disease": disease_result})

def weather(request):

    weather_data = None
    advice = None

    if request.method == "POST":

        city = request.POST.get("city")

        api_key = "YOUR_API_KEY"

        weather_client = WeatherAPI(api_key)

        weather = weather_client.get_weather(city)

        if weather:
            result = generate_farming_advice(weather)
            weather_data = result["weather"]
            advice = result["advice"]

    return render(
        request,
        "assistant/weather.html",
        {"weather": weather_data, "advice": advice},
    )

def chatbot(request):
    answer = None
    return render(request, "assistant/chatbot.html", {"answer": answer})