from django.shortcuts import render
from .utils import ml_predict

def home(request):
    result = None
    reasons = []

    if request.method == "POST":
        url = request.POST.get("url")
        result, reasons = ml_predict(url)

    return render(request, "index.html", {
		"result": result,
		"reasons": reasons
	})
