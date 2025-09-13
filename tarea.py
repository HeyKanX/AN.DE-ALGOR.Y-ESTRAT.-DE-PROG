class Perro:
    def __init__(self, nombre=""):
        self.nombre = nombre

    def muestra(self):
        print(f"Soy {self.nombre}")

perros = []

#metodos para el problema, mostrar y crear
def mostrar_menu():
    print("1) Crear un perro y agregarlo a la lista de perros")
    print("2) Mostrar todos los perros de la lista")
    print("3) Fin")

def crear_perro():
    nombre = input("Ingrese el nombre del perro: ")
    perro = Perro(nombre)
    perros.append(perro)
    print(f"{nombre} ha sido agregado a la lista de perros.")

def mostrar_perros():
    if len(perros) == 0:
        print("No hay perros en la lista.")
    else:
        for perro in perros:
            perro.muestra()

# Menú
while True:
    mostrar_menu()
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        crear_perro()
    elif opcion == "2":
        mostrar_perros()
    elif opcion == "3":
        print("Fin del programa.")
        break
    else:
        print("Opción no válida. Intente nuevamente.")
