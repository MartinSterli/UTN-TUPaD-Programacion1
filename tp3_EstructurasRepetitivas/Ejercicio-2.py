# Ejercicio 2  — “Acceso al Campus y Menú Seguro”

USUARIO_CORRECTO = "alumno"
CLAVE_CORRECTA = "python123"

pudoEntrar = 0
mensajeMenu = "1. Ver estado de inscripción\n" \
"2. Cambiar clave\n" \
"3. Mensaje motivacional\n" \
"4. Salir\n" \
"Ingresa una opcion: " \

for i in range(3):
    print(f"intento {i + 1}/3")
    usuario = input("Ingresa tu usuario: ")
    clave = input("Ingresa tu Clave: ")
    if usuario != USUARIO_CORRECTO or clave != CLAVE_CORRECTA:
        if i + 1  != 3:
            print(f"El usuario y contraseña estan mal, intentalo nuevamente.")
        else:
            print("Cuenta bloqueada.")
    else:
        print("\nBienvenido/a!\n")
        pudoEntrar = 1
        break
while pudoEntrar:
    menu = input(mensajeMenu)
    while menu.isdigit():
        menu = int(menu)
        if menu <= 0 or menu > 4:
            print("\nError, solo puedes elegir un numero entre las opciones mencionadas\n")
            menu = input(mensajeMenu)
        elif menu == 1:
            print("\nInscripto\n")
            menu = input(mensajeMenu)
        elif menu == 2:
            print("\nLa contraseña debe contener al menos 6 caracteres.\n")
            nuevaClave = input("\nNueva contraseña: ")
            confirmacionClave = input("\nConfirmar contraseña (asegurate de que coincidan): ")
            while nuevaClave != confirmacionClave or not len(nuevaClave) >= 6:
                print("\nRecuerda que deben coincidir y contener minimo 6 caracteres, vuelvelo a intentar:\n")
                nuevaClave = input("\nNueva contraseña: ")
                confirmacionClave = input("\nConfirmar contraseña: ")                
            print("\nHaz cambiado tu contraseña exitosamente.\n")
            menu = input(mensajeMenu)
        elif menu == 3:
            print("\nTu puedes lograrlo!\n")
            menu = input(mensajeMenu)
        elif menu == 4:
            print("\nAdios! Hasta la proxima!")
            break
    print("\nVuelvelo a intentar, recuerda que solo puedes escribir valores numericos.\n")
