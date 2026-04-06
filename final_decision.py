import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'  

from ml_model import predict_crop
from disease_prediction import predict_disease
from weather_api import get_weather, generate_farming_advice


def ai_decision_engine(
    n, p, k, temperature, humidity, ph, rainfall,
    city,
    image_path
):
    
    final_output = {}

    try:
        crop, crop_conf = predict_crop(
            n, p, k, temperature, humidity, ph, rainfall
        )

        final_output["crop"] = crop
        final_output["crop_confidence"] = round(crop_conf, 3)

        disease, disease_conf, top3 = predict_disease(image_path)

        final_output["disease"] = disease
        final_output["disease_confidence"] = round(disease_conf, 3)
        final_output["top3_diseases"] = top3

        weather = get_weather(city)

        if weather:
            advice = generate_farming_advice(weather)
            final_output["weather"] = weather
            final_output["weather_advice"] = advice
        else:
            final_output["weather"] = {}
            final_output["weather_advice"] = ["Weather data not available"]

        recommendations = []

        recommendations.append(
            f" Recommended Crop: {crop} ({round(crop_conf*100,2)}%)"
        )

        if "healthy" not in disease.lower():
            recommendations.append(
                f" Disease detected: {disease} ({round(disease_conf*100,2)}%)"
            )
            recommendations.append(" Apply pesticide/fungicide")
        else:
            recommendations.append(" Crop is healthy")

        recommendations.extend(final_output["weather_advice"])

        if weather:
            if weather["humidity"] > 80:
                risk = " High humidity → Disease risk"
            elif weather["temperature"] > 35:
                risk = " High temperature → Irrigation needed"
            else:
                risk = " Conditions stable"
        else:
            risk = " Weather data unavailable"

        final_output["risk"] = risk
        final_output["final_recommendations"] = recommendations

    except Exception as e:
        final_output["error"] = str(e)

    return final_output

#Test
if __name__ == "__main__":

    result = ai_decision_engine(
        n=90,
        p=42,
        k=43,
        temperature=25,
        humidity=80,
        ph=6.5,
        rainfall=200,
        city="Chennai",
        image_path="test_leaf.jpg"
    )

    print("\n FINAL DECISION:\n")

    print(f" Crop: {result.get('crop')} ({round(result.get('crop_confidence',0)*100,2)}%)")
    print(f" Disease: {result.get('disease')} ({round(result.get('disease_confidence',0)*100,2)}%)")

    print("\n Weather:")
    if result.get("weather"):
        for k, v in result["weather"].items():
            print(f"{k}: {v}")
    else:
        print("Not available")

    print("\n Risk:", result.get("risk"))

    print("\n Recommendations:")
    for rec in result.get("final_recommendations", []):
        print("-", rec)