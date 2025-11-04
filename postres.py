class NodoIngrediente:
    def __init__(self, nombre):
        self.nombre = nombre
        self.siguiente = None


class ListaIngredientes:
    def __init__(self):
        self.cabeza = None

    def insertar(self, nombre):
        if not nombre:
            return False
        nombre = nombre.strip().lower()
        if self.cabeza is None:
            self.cabeza = NodoIngrediente(nombre)
            return True
        actual = self.cabeza
        while actual.siguiente:
            if actual.nombre == nombre:
                return False
            actual = actual.siguiente
        if actual.nombre == nombre:
            return False
        actual.siguiente = NodoIngrediente(nombre)
        return True

    def eliminar(self, nombre):
        if self.cabeza is None:
            return False
        nombre = nombre.strip().lower()
        actual = self.cabeza
        anterior = None
        while actual:
            if actual.nombre == nombre:
                if anterior is None:
                    self.cabeza = actual.siguiente
                else:
                    anterior.siguiente = actual.siguiente
                return True
            anterior = actual
            actual = actual.siguiente
        return False

    def mostrar(self):
        elementos = []
        actual = self.cabeza
        while actual:
            elementos.append(actual.nombre)
            actual = actual.siguiente
        return elementos

    def fusionar(self, otra_lista):
        actual = otra_lista.cabeza
        while actual:
            self.insertar(actual.nombre)
            actual = actual.siguiente


class Postres:
    def __init__(self):
        self.postres = {}

    def imprimir_ingredientes(self, postre):
        if postre not in self.postres:
            print(f" El postre '{postre}' no existe.")
        else:
            ingredientes = self.postres[postre].mostrar()
            if ingredientes:
                print(f" Ingredientes de {postre}: {', '.join(ingredientes)}")
            else:
                print(f"El postre '{postre}' no tiene ingredientes registrados.")

    def insertar_ingrediente(self, postre, ingrediente):
        if postre not in self.postres:
            print(f" El postre '{postre}' no existe.")
            return
        exito = self.postres[postre].insertar(ingrediente)
        if exito:
            print(f" Ingrediente '{ingrediente}' agregado a '{postre}'.")
        else:
            print(f" El ingrediente '{ingrediente}' ya existe en '{postre}'.")

    def eliminar_ingrediente(self, postre, ingrediente):
        if postre not in self.postres:
            print(f" El postre '{postre}' no existe.")
            return
        exito = self.postres[postre].eliminar(ingrediente)
        if exito:
            print(f" Ingrediente '{ingrediente}' eliminado de '{postre}'.")
        else:
            print(f" Ingrediente '{ingrediente}' no encontrado en '{postre}'.")

    def alta_postre(self, postre, ingredientes):
        postre = postre.strip().lower()
        if postre in self.postres:
            print(f" El postre '{postre}' ya existe.")
            return
        lista = ListaIngredientes()
        for ing in ingredientes:
            lista.insertar(ing)
        self.postres[postre] = lista
        print(f" Postre '{postre}' agregado con {len(ingredientes)} ingredientes.")

    def baja_postre(self, postre):
        postre = postre.strip().lower()
        if postre not in self.postres:
            print(f" El postre '{postre}' no existe.")
        else:
            del self.postres[postre]
            print(f" Postre '{postre}' eliminado correctamente.")

    def eliminar_repetidos(self):
        nombres = list(self.postres.keys())
        unicos = {}
        repetidos = 0
        for nombre in nombres:
            if nombre not in unicos:
                unicos[nombre] = self.postres[nombre]
            else:
                unicos[nombre].fusionar(self.postres[nombre])
                repetidos += 1
        self.postres = unicos
        print(f" Se eliminaron {repetidos} postres duplicados (fusionando sus listas).")

    def mostrar_todo(self):
        if not self.postres:
            print(" No hay postres registrados.")
            return
        print("\n LISTA COMPLETA DE POSTRES:")
        for nombre, lista in sorted(self.postres.items()):
            print(f"   {nombre.capitalize()} -> {', '.join(lista.mostrar())}")

def menu():
    sistema = Postres()

    while True:
        print("\n==============================")
        print(" SISTEMA DE POSTRES")
        print("==============================")
        print("1. Ver ingredientes de un postre")
        print("2. Agregar ingrediente a un postre")
        print("3. Eliminar ingrediente de un postre")
        print("4. Dar de alta un postre")
        print("5. Dar de baja un postre")
        print("6. Eliminar postres repetidos")
        print("7. Mostrar todos los postres")
        print("0. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            postre = input("Nombre del postre: ").lower()
            sistema.imprimir_ingredientes(postre)

        elif opcion == "2":
            postre = input("Nombre del postre: ").lower()
            ingrediente = input("Ingrediente a agregar: ").lower()
            sistema.insertar_ingrediente(postre, ingrediente)

        elif opcion == "3":
            postre = input("Nombre del postre: ").lower()
            ingrediente = input("Ingrediente a eliminar: ").lower()
            sistema.eliminar_ingrediente(postre, ingrediente)

        elif opcion == "4":
            postre = input("Nombre del nuevo postre: ").lower()
            ingredientes = input("Lista de ingredientes (separados por coma): ").lower().split(",")
            ingredientes = [i.strip() for i in ingredientes if i.strip()]
            sistema.alta_postre(postre, ingredientes)

        elif opcion == "5":
            postre = input("Nombre del postre a eliminar: ").lower()
            sistema.baja_postre(postre)

        elif opcion == "6":
            sistema.eliminar_repetidos()

        elif opcion == "7":
            sistema.mostrar_todo()

        elif opcion == "0":
            print(" Saliendo del sistema...")
            break

        else:
            print(" Opción inválida, intenta nuevamente.")

if __name__ == "__main__":
    menu()
