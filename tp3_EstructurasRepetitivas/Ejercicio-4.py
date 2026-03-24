# Ejercicio 4 — “Escape Room: La Bóveda”

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = 0
codigo_parcial = ""

racha_forzar = 0

nombre = input("Nombre del agente: ")
while not nombre.isalpha():
    print("El nombre solo debe contener letras.")
    nombre = input("Nombre del agente: ")

print("\nBienvenido agente " + nombre + "\n")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    print("\nEnergia:", energia, "| Tiempo:", tiempo, "| Cerraduras abiertas:", cerraduras_abiertas, "| Alarma:", alarma)

    if alarma == 1:
        if tiempo <= 3:
            if cerraduras_abiertas < 3:
                print("\nEl sistema se ha bloqueado por la alarma")
                break

    print("\n1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")

    opcion = input("Elige una opcion: ")
    while not opcion.isdigit():
        print("Debes ingresar un numero.")
        opcion = input("Elige una opcion: ")

    opcion = int(opcion)

    if opcion <= 0 or opcion > 3:
        print("Debes elegir una opcion valida.")

    elif opcion == 1:
        energia = energia - 20
        tiempo = tiempo - 2
        racha_forzar = racha_forzar + 1

        if racha_forzar == 3:
            print("\nForzaste demasiadas veces seguidas, la cerradura se trabo.")
            alarma = 1
        else:
            if energia < 40:
                print("\nHay riesgo de activar la alarma.")
                riesgo = input("Elige un numero del 1 al 3: ")
                while not riesgo.isdigit():
                    print("Numero invalido.")
                    riesgo = input("Elige un numero del 1 al 3: ")
                
                riesgo = int(riesgo)

                if riesgo == 1 or riesgo == 2 or riesgo == 3:
                    if riesgo == 3:
                        alarma = 1
                        print("Se activo la alarma.")
                else:
                    print("Numero fuera de rango.")

            if alarma == 0:
                cerraduras_abiertas = cerraduras_abiertas + 1
                print("Abriste una cerradura.")

    elif opcion == 2:
        energia = energia - 10
        tiempo = tiempo - 3
        racha_forzar = 0

        print("\nHackeando panel")

        for i in range(4):
            print("Paso", i + 1, "completado")
            codigo_parcial = codigo_parcial + "A"

        print("Codigo parcial:", codigo_parcial)

        if len(codigo_parcial) >= 8:
            if cerraduras_abiertas < 3:
                cerraduras_abiertas = cerraduras_abiertas + 1
                print("Se abrio una cerradura automaticamente.")

    elif opcion == 3:
        energia = energia + 15
        if energia > 100:
            energia = 100
        tiempo = tiempo - 1
        racha_forzar = 0

        if alarma == 1:
            energia = energia - 10
            print("La alarma te quita energia extra.")

        print("Descansaste.")

if cerraduras_abiertas == 3:
    print("\nAbriste la boveda! Victoria!")
elif energia <= 0 or tiempo <= 0:
    print("\nTe quedaste sin energia o tiempo. Derrota.")
elif alarma == 1 and tiempo <= 3:
    print("\nEl sistema se bloqueo por la alarma. Derrota.")