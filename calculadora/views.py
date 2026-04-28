
from django.shortcuts import render

def calcular_imc(request):
    resultado = None
    classificacao = ""
    
    if request.method == 'POST':
        peso = float(request.POST.get('peso'))
        altura = float(request.POST.get('altura')) / 100
        try:
            imc = peso / (altura ** 2)
        except ZeroDivisionError:
            return render(request, 'calculadora/index.html', 
            {
                'resultado': "Erro!!!", 
                'classificacao': "A altura não pode ser zero!!!"
            }
            )
        resultado = f"{imc:.2f}".replace('.', ',')

        if imc < 18.5:
            classificacao = "Abaixo do peso"
        elif imc >= 18.5 and imc < 24.9:
            classificacao = "Peso normal"
        elif imc >= 25.0 and imc < 29.9:
            classificacao = "Sobrepeso"
        elif imc >= 30.0 and imc < 34.9:
            classificacao = "Obesidade Grau I"
        elif imc >= 35.0 and imc < 39.9:
            classificacao = "Obesidade Grau II"
        else:
            classificacao = "Obesidade Grau III (Mórbida)"
    
    return render(request, 'calculadora/index.html', {
        'resultado': resultado, 
        'classificacao': classificacao
    })

def texto1 (valor = None):
    return render(valor, 'calculadora/pag1.html')

def texto2 (valor0 = None):
    return render(valor0, 'calculadora/pag2.html')

def texto3 (valor1 = None):
    return render(valor1, 'calculadora/pag3.html')

def texto4 (valor2 = None):
    return render(valor2, 'calculadora/pag4.html')