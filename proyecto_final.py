#Juego Piedra, Papel o Tijera.
import random as r
puntaje_jugador=0
puntaje_computadora=0
eleccion_del_jugador=0
ronda=1
while eleccion_del_jugador != 4: 
    eleccion_computadora=r.randint(1,3)
    print(f"Ronda #{ronda}:")
    print("Seleccione Alguna de las Opciones: ")
    print("1). Piedra")
    print("2). Papel")
    print("3). Tijera")
    print("4). Salir del Juego")
    eleccion_del_jugador=int(input("Ingresa Tu Opción: "))
    if eleccion_del_jugador == 1 and eleccion_computadora == 1 or eleccion_del_jugador == 2 and eleccion_computadora == 2 or eleccion_del_jugador == 3 and eleccion_computadora == 3:
        print(f"La  Computadora Eligio: {eleccion_computadora}")
        print("¡Fué un Empate!, Obtuvieron: 0 Puntos.")
        print(f"Tu Puntuación: {puntaje_jugador} Puntos")
        print(f"Puntuación Computadora: {puntaje_computadora} Puntos")
        ronda+=1
        print('\n')
    elif eleccion_del_jugador == 1 and eleccion_computadora == 2 or eleccion_del_jugador == 2 and eleccion_computadora == 3 or eleccion_del_jugador == 3 and eleccion_computadora == 1:
        print(f"La  Computadora Eligio: {eleccion_computadora}")
        print("Perdiste, Ganó la Computadora.")
        puntaje_computadora+=1
        print(f"Tu Puntuación: {puntaje_jugador} Puntos")
        print(f"Puntuación Computadora: {puntaje_computadora} Puntos")
        ronda+=1
        print('\n')
    elif eleccion_del_jugador == 1 and eleccion_computadora == 3 or eleccion_del_jugador == 2 and eleccion_computadora == 1 or eleccion_del_jugador == 3 and eleccion_computadora == 2:
        print(f"La  Computadora Eligio: {eleccion_computadora}")
        print("¡Ganaste!")
        puntaje_jugador+=1
        print(f"Tu Puntuación: {puntaje_jugador} Puntos")
        print(f"Puntuación Computadora: {puntaje_computadora} Puntos")
        ronda+=1
        print('\n')
    elif eleccion_del_jugador == 4:
        print("Saliste del Juego.")
    else:
        print("Error. Por Favor, Seleccione una Opción Válida.")
        print('\n')
if eleccion_del_jugador == 4:
    if puntaje_jugador > puntaje_computadora: 
        print(f"¡Eres el Ganador!, Obtuviste un Puntaje de: {puntaje_jugador} Puntos.")
    elif puntaje_jugador == 0 and puntaje_computadora == 0:
        print("---------------------------")
    elif puntaje_jugador == puntaje_computadora:
        print(f"¡Es un Empate!, Ambos Obtuvieron: {puntaje_computadora} Puntos.")
    else:
        print(f"¡Ganó la Computadora!, Obtuvo: {puntaje_computadora} Puntos.")