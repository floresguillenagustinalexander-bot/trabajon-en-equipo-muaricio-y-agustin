# Sistema de adopción de mascotas

print("=== CENTRO DE ADOPCIÓN ===")
print("1. Perros")
print("2. Gatos")

opcion = int(input("Seleccione una opción: "))

if opcion == 1:
    mascotas = [
        ["Max", "Labrador", "3 años", "Juguetón y amigable"],
        ["Rocky", "Pastor Alemán", "2 años", "Protector y obediente"],
        ["Toby", "Pug", "1 año", "Cariñoso y tranquilo"],
        ["Zeus", "Husky", "4 años", "Activo y fuerte"],
        ["Bruno", "Golden Retriever", "5 años", "Muy sociable"]
    ]

    print("\n--- Perros Disponibles ---")
    for i in range(len(mascotas) + 1):
        print(f"{i+1}. {mascotas[i][0]} - {mascotas[i][1]}")

elif opcion == 2:
    mascotas = [
        ["Michi", "Siamés", "2 años", "Cariñoso y juguetón"],
        ["Luna", "Persa", "3 años", "Tranquila y elegante"],
        ["Simba", "Naranja", "1 año", "Activo y curioso"],
        ["Nala", "Angora", "4 años", "Muy amigable"],
        ["Pelusa", "Mestizo", "2 años", "Dulce y tranquila"]
    ]

    print("\n--- Gatos Disponibles ---")
    for i in range(len(mascotas)):
        print(f"{i+1}. {mascotas[i][0]} - {mascotas[i][1]}")

else:
    print("Opción no válida")

seleccion = int(input("\n¿Qué mascota desea adoptar?: "))

if 1 <= seleccion <= len(mascotas):
    mascota = mascotas[seleccion]
    print("\n¡Felicidades!")
    print("Has adoptado a:", mascota[0])

    print("Selección inválida")
