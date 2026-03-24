lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""

mensajeMenu = "1. Reservar turno\n" \
"2. Cancelar turno(por nombre)\n" \
"3. Ver agenda del dia\n" \
"4. Ver resumen general\n" \
"5. Cerrar sistema\n" \
"Ingresa una opcion: " \

salir = 1
nombre = input("Como es tu nombre?: ")
while not nombre.isalpha():
    print("Error, el nombre no puede contener valores numericos.")
    nombre = input("Como es tu nombre?: ")

while salir:
    menu = input(mensajeMenu)
    while not menu.isdigit():
        print("Tienes que elegir un numero")
        menu = input(mensajeMenu)
    menu = int(menu)
    if menu <= 0 or menu > 5:
        print("Tienes que elegir un numero que este entre las opciones")
    elif menu == 1:
        dia = input("Elige un dia:\n" \
        "1 = Lunes\n" \
        "2 = martes\n")
        while not dia.isdigit() or (int(dia) != 1 and int(dia) != 2):
            print("Recuerda que solo puedes elegir valores numericos que esten entre las opciones.")
            dia = input("Elige un dia:\n" \
        "1 = Lunes\n" \
        "2 = martes\n")
        dia = int(dia)
        if dia == 1:
            nombrePaciente = input("Nombre del paciente? ")
            while not nombrePaciente.isalpha():
                print("Error, el nombre no puede contener valores numericos.")
                nombrePaciente = input("Nombre del paciente? ")
            if lunes1 == "":
                lunes1 = nombrePaciente
            elif lunes2 == "":
                if lunes1 != nombrePaciente:
                    lunes2 = nombrePaciente
                else:
                    print("Ya tienes un turno agendado.")
            elif lunes3 == "":
                if lunes1 != nombrePaciente and lunes2 != nombrePaciente:
                    lunes3 = nombrePaciente
                else:
                    print("Ya tienes un turno agendado.")
            elif lunes4 == "":
                if lunes1 != nombrePaciente and lunes2 != nombrePaciente and lunes3 != nombrePaciente:
                    lunes4 = nombrePaciente
                else: 
                    print("Ya tienes un turno agendado.")
            else:
                print("Ya no hay turnos disponibles para el lunes.")
        elif dia == 2:
            nombrePaciente = input("Nombre del paciente?: ")
            while not nombrePaciente.isalpha():
                print("Error, el nombre no puede contener valores numericos.")
                nombrePaciente = input("Nombre del paciente?: ")
            if martes1 == "":
                martes1 = nombrePaciente
            elif martes2 == "":
                if martes1 != nombrePaciente:
                    martes2 = nombrePaciente
                else:
                    print("Ya tienes un turno agendado para este dia.")
            elif martes3 == "":
                if martes1 != nombrePaciente and martes2 != nombrePaciente:
                    martes3 = nombrePaciente
                else:
                    print("Ya tienes un turno agendado para este dia.")
            else:
                print("Ya no hay turnos disponibles para el martes.")
    elif menu == 2:
        nombreCancelar = input("Para cancelar el turno, ingrese el nombre del paciente: ")
        while not nombreCancelar.isalpha():
            print("Error, el nombre no puede contener valores numericos.")
            nombreCancelar = input("Nombre del paciente?: ")
        diaCancelar = input("De que dia quieres cancelar el turno?\n" \
        "1 = Lunes\n" \
        "2 = Martes\n")
        while not diaCancelar.isdigit() or (int(diaCancelar) != 1 and int(diaCancelar) != 2):
            print("Recuerda que solo puedes elegir valores numericos que esten entre las opciones.")
            diaCancelar = input("Elige un dia:\n" \
        "1 = Lunes\n" \
        "2 = martes\n")
        diaCancelar = int(diaCancelar)
        if diaCancelar == 1:
            if nombreCancelar == lunes1:
                lunes1 = ""
                print(f"Haz cancelado el turno del Lunes de {nombreCancelar} con exito")
            elif nombreCancelar == lunes2:
                lunes2 = ""
                print(f"Haz cancelado el turno del Lunes de {nombreCancelar} con exito")
            elif nombreCancelar == lunes3:
                lunes3 = ""
                print(f"Haz cancelado el turno del Lunes de {nombreCancelar} con exito")
            elif nombreCancelar == lunes4:
                lunes4 = ""
                print(f"Haz cancelado el turno del Lunes de {nombreCancelar} con exito")
            else:
                print("No hay ningun turno con ese nombre\n")
        elif diaCancelar == 2:
            if nombreCancelar == martes1:
                martes1 = ""
                print(f"Haz cancelado el turno del Martes de {nombreCancelar} con exito")
            elif nombreCancelar == martes2:
                martes2 = ""
                print(f"Haz cancelado el turno del Martes de {nombreCancelar} con exito")
            elif nombreCancelar == martes3:
                martes3 = ""      
                print(f"Haz cancelado el turno del Martes de {nombreCancelar} con exito")  
            else:
                print("No hay ningun turno con ese nombre\n")    
    elif menu == 3:
                print(f"\nTurnos del dia Lunes\n")
                if lunes1 == "":
                    print("Primer turno: Libre")
                else:
                    print(f"Primer turno: {lunes1}")
                if lunes2 == "":
                    print("Segundo turno: Libre")
                else: 
                    print(f"Segundo turno: {lunes2}")
                if lunes3 == "":
                    print("Tercer turno: Libre")
                else:
                    print(f"Tercer turno: {lunes3}")
                if lunes4 == "":
                    print("Cuarto turno: Libre\n")
                else:
                    print(f"Cuarto turno: {lunes4}\n")
                print("\nTurnos del dia Martes\n")
                if martes1 == "":
                    print("Primer turno: Libre")
                else: 
                    print(f"Primer turno: {martes1}")
                if martes2 == "":
                    print("Segundo turno: Libre")
                else:
                    print(f"Segundo turno: {martes2}")
                if martes3 == "":
                    print("Tercer turno: Libre\n")
                else:
                    print(f"Tercer turno: {martes3}\n")
    elif menu == 4:
        turnosDisponiblesLunes = 0
        turnosOcupadosLunes = 0
        turnosDisponiblesMartes = 0
        turnosOcupadosMartes = 0
        if lunes1 == "":
            turnosDisponiblesLunes = turnosDisponiblesLunes + 1
        else: turnosOcupadosLunes = turnosOcupadosLunes + 1
        
        if lunes2 == "":
            turnosDisponiblesLunes = turnosDisponiblesLunes + 1
        else: turnosOcupadosLunes = turnosOcupadosLunes + 1

        if lunes3 == "":
            turnosDisponiblesLunes = turnosDisponiblesLunes + 1
        else: turnosOcupadosLunes = turnosOcupadosLunes + 1

        if lunes4 == "":
            turnosDisponiblesLunes = turnosDisponiblesLunes + 1
        else: turnosOcupadosLunes = turnosOcupadosLunes + 1

        if martes1 == "":
            turnosDisponiblesMartes = turnosDisponiblesMartes + 1
        else: turnosOcupadosMartes = turnosOcupadosMartes +1

        if martes2 == "":
            turnosDisponiblesMartes = turnosDisponiblesMartes + 1
        else: turnosOcupadosMartes = turnosOcupadosMartes +1

        if martes3 == "":
            turnosDisponiblesMartes = turnosDisponiblesMartes + 1
        else: turnosOcupadosMartes = turnosOcupadosMartes +1
        
        diaConMasTurnos = ""
        if turnosOcupadosLunes > turnosOcupadosMartes:
            diaConMasTurnos = f"El dia con mas turnos es el lunes, con {turnosOcupadosLunes} turnos ocupados."
        elif turnosOcupadosLunes == turnosOcupadosMartes:
            diaConMasTurnos = f"El Lunes y el Martes tienen la misma cantidad de turnos, con {turnosOcupadosLunes} turnos ocupados."
        else:
            diaConMasTurnos = f"El dia con mas turnos es el martes, con {turnosOcupadosMartes} turnos ocupados"

        print(f"\nEl dia Lunes tiene:\n" 
            f"\n{turnosDisponiblesLunes} turnos disponibles\n"
            f"{turnosOcupadosLunes} turnos ocupados\n"
            "\nEl dia Martes tiene:\n"
            f"\n{turnosDisponiblesMartes} turnos disponibles\n"
            f"{turnosOcupadosMartes} turnos ocupados\n"

            f"{diaConMasTurnos}\n")
    elif menu == 5:
        print("Cerrar sistema")
        break