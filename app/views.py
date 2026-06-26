from django.shortcuts import render
from .utils import predict_risk

def home(request):
    return render(request, "form.html")


def predict(request):
    if request.method == "POST":

        features = [
            float(request.POST.get("age", 0)),
            float(request.POST.get("smoking_years", 0)),
            float(request.POST.get("pack_years", 0)),
            float(request.POST.get("bmi", 0)),
            float(request.POST.get("crp_level", 0)),
            float(request.POST.get("fev1_x10", 0)),
            float(request.POST.get("oxygen_saturation", 0)),
            float(request.POST.get("air_pollution_index", 0)),
            float(request.POST.get("smoker", 0)),
            float(request.POST.get("chronic_cough", 0)),
            float(request.POST.get("shortness_of_breath", 0)),
            float(request.POST.get("copd", 0)),
            float(request.POST.get("family_history_cancer", 0))
        ]

        risk = predict_risk(features)

        # 🧠 RİSK SINIFLANDIRMA
        if risk < 0.3:
            level = "Low Risk"
            next_step = "No CNN needed"

        elif risk < 0.6:
            level = "Medium Risk"
            next_step = "Clinical monitoring"

        else:
            level = "High Risk"
            next_step = "Send to CNN (CT Scan required)"

        return render(request, "result.html", {
            "raw_risk": risk, # Use this for {% if %} logic
            "risk": f"{risk:.2%}", # Use this for display
            "level": level,
            "next_step": next_step
        })