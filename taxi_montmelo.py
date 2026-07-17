import random

# Directorio de teléfonos de taxi de Montmeló (Barcelona)
TELEFONOS_TAXI = [
    {"nombre": "Ràdio Taxi Montmeló", "telefono": "93 000 00 01"},
    {"nombre": "Taxi Montmeló 24h", "telefono": "93 000 00 02"},
    {"nombre": "Taxi Vallès Oriental", "telefono": "93 000 00 03"},
]

TARIFA_BAJADA_BANDERA = 2.50   # euros
TARIFA_POR_KM = 1.20           # euros por km


def mostrar_telefonos():
    print("\n=== Teléfonos de taxi en Montmeló ===")
    for i, taxi in enumerate(TELEFONOS_TAXI, start=1):
        print(f"{i}. {taxi['nombre']}: {taxi['telefono']}")
    print()


def pedir_taxi():
    print("\n=== Pedir un taxi ===")
    origen = input("¿Desde dónde sales? ").strip() or "Montmeló centro"
    destino = input("¿A dónde vas? ").strip() or "Destino sin especificar"

    while True:
        try:
            km = float(input("Distancia estimada del trayecto (km): ").replace(",", "."))
            if km < 0:
                print("La distancia no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Por favor, introduce un número válido.")

    precio = TARIFA_BAJADA_BANDERA + km * TARIFA_POR_KM
    taxi = random.choice(TELEFONOS_TAXI)
    espera = random.randint(3, 12)

    print("\n--- Confirmación del servicio ---")
    print(f"Compañía: {taxi['nombre']} ({taxi['telefono']})")
    print(f"Trayecto: {origen} -> {destino}")
    print(f"Distancia: {km:.1f} km")
    print(f"Precio estimado: {precio:.2f} €")
    print(f"Tu taxi llegará en unos {espera} minutos. ¡Buen viaje!\n")


def menu():
    print("=== Teléfono Taxi Montmeló ===")
    while True:
        print("1. Ver teléfonos de taxi")
        print("2. Pedir un taxi")
        print("3. Salir")
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            mostrar_telefonos()
        elif opcion == "2":
            pedir_taxi()
        elif opcion == "3":
            print("¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Inténtalo de nuevo.\n")


if __name__ == "__main__":
    menu()
