from django.shortcuts import render


def analizador(request):

    resultado = None

    if request.method == "POST":

        numeros = request.POST.get("numeros")
        operacion = request.POST.get("operacion")

        lista = list(map(int, numeros.split(",")))

        if operacion == "suma_totalnumero":
            resultado = suma_totalnumeros(lista)

        elif operacion == "promedio":
            resultado = promedio(lista)

        elif operacion == "mayor":
            resultado = mayor(lista)

        elif operacion == "menor":
            resultado = menor(lista)

        elif operacion == "pares":
            resultado = pares(lista)

        elif operacion == "impares":
            resultado = impares(lista)

        elif operacion == "cuadrados":
            resultado = cuadrados(lista)

        elif operacion == "mayores10":
            resultado = mayores10(lista)

        elif operacion == "menores20":
            resultado = menores20(lista)

        elif operacion == "duplicar":
            resultado = duplicar(lista)

    return render(request, "index.html", {"resultado": resultado})

def suma_totalnumeros(lista):

    suma = 0

    for numero in lista:

        suma += numero

    return suma

def promedio(lista):

    return sum(lista) / len(lista)

def mayor(lista):

    mayor=lista[0]

    for numero in lista:

        if numero>mayor:

            mayor=numero

    return mayor


def menor(lista):

    menor=lista[0]

    for numero in lista:

        if numero<menor:

            menor=numero

    return menor


def pares(lista):

    return list(filter(lambda x: x % 2 == 0, lista))

def impares(lista):

    return list(filter(lambda x: x % 2 != 0, lista))

def cuadrados(lista):

    return list(map(lambda x:x**2,lista))


def mayores10(lista):

    return list(filter(lambda x:x>10,lista))

def menores20(lista):

    return list(filter(lambda x: x < 20, lista))

def duplicar(lista):

    return list(map(lambda x: x * 2, lista))