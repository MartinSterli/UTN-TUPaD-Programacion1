# Ejercicio 5 — “Escape Room: La Arena del Gladiador”

print("--- BIENVENIDO A LA ARENA ---")

nombre = input("Nombre del Gladiador: ")
while not nombre.isalpha():
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

vida_jugador = 100
vida_enemigo = 100
pociones = 3
daño_jugador = 15
daño_enemigo = 12
turno_jugador = 1

print("\n=== INICIO DEL COMBATE ===")

while vida_jugador > 0 and vida_enemigo > 0:

    print(f"\n{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
    print("Elige accion:")
    print("1. Ataque Pesado")
    print("2. Rafaga Veloz")
    print("3. Curar")

    opcion = input("Opcion: ")
    while not opcion.isdigit():
        print("Error: Ingrese un numero valido.")
        opcion = input("Opcion: ")

    opcion = int(opcion)

    if opcion <= 0 or opcion > 3:
        print("Error: opcion fuera de rango.")

    elif opcion == 1:
        if vida_enemigo < 20:
            daño = daño_jugador * 1.5
            vida_enemigo = vida_enemigo - daño
            print(f"Golpe critico. Atacaste por {daño} de daño")
        else:
            vida_enemigo = vida_enemigo - daño_jugador
            print(f"Atacaste al enemigo por {daño_jugador} de daño")

    elif opcion == 2:
        print(">> Inicias una rafaga de golpes")
        for i in range(3):
            vida_enemigo = vida_enemigo - 5
            print("> Golpe conectado por 5 de daño")

    elif opcion == 3:
        if pociones > 0:
            vida_jugador = vida_jugador + 30
            pociones = pociones - 1
            print("Usaste una poción, recuperaste 30 de vida")
        else:
            print("No quedan pociones")

    if vida_enemigo > 0:
        vida_jugador = vida_jugador - daño_enemigo
        print(f">> El enemigo te ataco por {daño_enemigo} puntos")

if vida_jugador > 0:
    print(f"\nVICTORIA. {nombre} ha ganado la batalla.")
else:
    print("\nDERROTA. Has caido en combate.")