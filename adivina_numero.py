import random

def jugar():
    numero_secreto = random.randint(1, 100)
    intentos = 0
    max_intentos = 7

    print("=== Adivina el número ===")
    print(f"Tengo un número entre 1 y 100. Tienes {max_intentos} intentos.")
    print()

    while intentos < max_intentos:
        intentos += 1
        restantes = max_intentos - intentos

        try:
            intento = int(input(f"Intento {intentos}/{max_intentos} - Tu número: "))
        except ValueError:
            print("Por favor ingresa un número válido.\n")
            intentos -= 1
            continue

        if intento == numero_secreto:
            print(f"\n¡Felicidades! Adivinaste el número {numero_secreto} en {intentos} intento(s)!")
            return
        elif intento < numero_secreto:
            print(f"Demasiado bajo. {'Te quedan ' + str(restantes) + ' intentos.' if restantes > 0 else ''}\n")
        else:
            print(f"Demasiado alto. {'Te quedan ' + str(restantes) + ' intentos.' if restantes > 0 else ''}\n")

    print(f"\nSe acabaron los intentos. El número era {numero_secreto}. ¡Inténtalo de nuevo!")

jugar()
