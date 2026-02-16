from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Patient

# --------------------------
# GET /patient/list/
# --------------------------
@csrf_exempt
def list_patients(request):
    if request.method == "GET":
        patients = Patient.objects.all().order_by("id")

        patient_list = [
            {"id": p.id, "name": p.name}
            for p in patients
        ]

        return JsonResponse({"success": True, "patients": patient_list}, status=200)

    return JsonResponse({"success": False, "message": "Invalid request method"}, status=405)


# --------------------------
# POST /patient/add/
# --------------------------
@csrf_exempt
def add_patient(request):
    if request.method == "POST":
        import json
        try:
            data = json.loads(request.body.decode("utf-8"))
            name = data.get("name")
            age = data.get("age")
            gender = data.get("gender")
            notes = data.get("notes")

            patient = Patient.objects.create(
                name=name,
                age=age,
                gender=gender,
                notes=notes
            )

            return JsonResponse({
                "success": True,
                "message": "Patient added successfully",
                "patient": {
                    "id": patient.id,
                    "name": patient.name
                }
            }, status=201)

        except Exception as e:
            return JsonResponse({"success": False, "message": str(e)}, status=400)

    return JsonResponse({"success": False, "message": "Invalid request method"}, status=405)
