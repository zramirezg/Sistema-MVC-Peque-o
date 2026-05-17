from controllers.empleado_controller import EmpleadoController

def menu():
    ctrl = EmpleadoController()

    while True:
        print("\n--- MENÚ ---")
        print("1. Crear empleado")
        print("2. Listar empleados")
        print("3. Salir")

        op = input("Elige una opción: ")

        if op == "1":
            nombre = input("Nombre: ")
            sueldo = float(input("Sueldo: "))
            ctrl.crear(nombre, sueldo)

        elif op == "2":
            ctrl.listar()

        elif op == "3":
            print("Saliendo...")
            break

        else:
            print("Opción inválida")

menu()