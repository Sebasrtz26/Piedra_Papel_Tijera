
#Importa el modulo random para elegir al azar una jugada 
import random

#contadores para poder ir almeacenando el numero  de victorias, derrotas y empates, en la sesion
victorias = 0
derrotas = 0
empates = 0

#variante de control para mantener el bucle principal
seguir = "si"

while seguir == "si":
    opciones = ("piedra", "papel", "tijera")
    print("Opciones disponibles:", opciones)

    #Sirve para que la lista de opciones se recorra     
    for opcion in opciones:
        print("*", opcion)
    
    #El .lower() ayuda a que no importe si el usuario ingresa mayusculas o minusculas    
    usuario = input("Elige una opción: ").lower()
    #Bloquea la entrada de opciones no validas y obliga al usuario a pober alguna de las opciones validas
    while(
         usuario != "piedra"
         and usuario != "papel"
         and usuario!= "tijera"
    ):
         print("Opcion no valida")
         usuario=input("Elige una opocion valida: ").lower()

# El comando random.choice hace que la computadora elija al azar una de las opciones dadas
    computadora = random.choice(opciones)
    print(": ", computadora)

    #Encuentra los posibles resultados y las posibles combinanciones que se peudan dar 
    if usuario == computadora:
        print("Empate")
        empates += 1
        
    elif (usuario == "piedra" and computadora == "tijera") or (usuario == "papel" and computadora == "piedra") or (usuario == "tijera" and computadora == "papel"):
        print("¡Ganaste!")
        victorias += 1

    
    else:
        print("Perdiste")
        derrotas += 1

    seguir = input("¿Deseas jugar otra vez? (si/no): ").lower()

#Imprime el numero de victoria, empates y derrotas acumuldas durante la sesion
print("RESULTADOS: ")
print("Victorias:", victorias)
print("Derrotas:", derrotas)
print("Empates:", empates)
print("Fin del juego")