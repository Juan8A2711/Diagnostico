nombre_completo = "pedro"
altura = 1.81
edad2 = 20
es_estudiante = "true"

print(nombre_completo)
print(altura)
print(edad2)
print(es_estudiante)





# sistema de entrada a la discoteca 

edad = 18

if edad >= 18:
    print("¡Bienvenido a la fiesta VIP!")
elif edad >= 12:
    print("Acceso denegado")





dinero = 50
precio = 60

me_alcanza = dinero >= precio
if me_alcanza:
    print("Me alcanza")
else:
    me_falta = dinero - precio
    print("No alcanza",me_falta)


# Mi playlist musical

canciones = ["lovely", "Ride_The_Lightning", "Blackened"] 
canciones.append("wildflower")
print("El numero de canciones es:",len(canciones))


def convertir_dolares_a_pesos(dolares):
    pesos = dolares * 4000
    return pesos 

print(convertir_dolares_a_pesos(30))

import random

respuestas = ["Si", "No", "Tal vez"]

respuesta_oraculo = random.choice(respuestas)

print("El oraculo dice:", respuesta_oraculo)

