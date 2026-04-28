from django.shortcuts import render

def calcular_letras(request):
    resultado = None

    if request.method == "POST":
        frase = request.POST.get("frase", "")
        resultado = len(frase.replace(" ", ""))

    return render(request, "contletras/index.html", {"resultado": resultado})