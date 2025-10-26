import random
import time

puntus = 0
puntor = 0

vfg= int(0)
vfp= int(0)

while puntor < 5 and puntus < 5:
    selus = input("Escoge piedra, papel, o tijera ")

    selor = random.randint(1,3)

    print("Yo escojo... ")

    time.sleep(0.5)

    if selor == 1:
        print("✂")
    elif selor == 2:
        print("o")
    else:
        print("▯")

    if selus == "piedra" and selor == 1:
        print("Has ganado ^u^")
        puntus = puntus + 1
    elif selus == "piedra" and selor == 2:
        print("empate ·-·")
    elif selus == "piedra" and selor == 3:
        print("Has perdido 🤣")
        puntor = puntor + 1
    elif selus == "tijera" and selor == 1:
        print("empate ·-·")
    elif selus == "tijera" and selor == 2:
        print("Has perdido 🤣")
        puntor = puntor + 1
    elif selus == "tijera" and selor == 3:
        print("Has ganado ^u^")
        puntus = puntus + 1
    elif selus == "papel" and selor == 1:
        print("Has perdido 🤣")
        puntor = puntor + 1
    elif selus == "papel" and selor == 2:
        print("Has ganado ^u^")
        puntus = puntus + 1
    elif selus == "papel" and selor == 3:
        print("empate ·-·")
    else:
        print("error 404(i guess, no me hagas mucho caso tampoco)")
    
    time.sleep(0.1)

    print("Mis puntos",puntor)
    print("Tus puntos",puntus)

    time.sleep(0.5)
