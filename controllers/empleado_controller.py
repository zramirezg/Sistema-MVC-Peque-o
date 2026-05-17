from models.empleado import Empleado

class EmpleadoController:
    def __init__(self):
        self.lista = []

    def crear(self, nombre, sueldo):
        emp = Empleado(nombre, sueldo)
        self.lista.append(emp)
        print("Empleado creado correctamente")

    def listar(self):
        if len(self.lista) == 0:
            print("No hay empleados")
        else:
            print("\nLista de empleados:")
            for e in self.lista:
                print(f"Nombre: {e.nombre} | Sueldo: {e.sueldo}")