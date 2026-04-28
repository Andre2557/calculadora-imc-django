from django.urls import path
from . import views

urlpatterns = [
    path('imc/', views.calcular_imc, name='calculadora_imc'),
    path('pag1/', views.texto1, name='Página 1'),
    path('pag2/', views.texto2, name='Página 2'),
    path('pag3/', views.texto3, name='Página 3'),
    path('pag4/', views.texto4, name='Página 4'),
]