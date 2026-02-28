# ============================================
# Clase Inventario
# Gestiona todos los productos usando un diccionario
# ============================================

import json
from modelos.producto import Producto


class Inventario:

    # Constructor: inicializa el diccionario donde se almacenarán los productos
    def __init__(self):
        # Diccionario:
        # Clave -> ID del producto
        # Valor -> Objeto Producto
        self.productos = {}

    # ==========================================
    # Añadir un nuevo producto al inventario
    # ==========================================
    def agregar_producto(self, producto):
        if producto.get_id() in self.productos:
            print("Error: Ya existe un producto con ese ID.")
        else:
            self.productos[producto.get_id()] = producto
            print("Producto agregado correctamente.")

    # ==========================================
    # Eliminar un producto por ID
    # ==========================================
    def eliminar_producto(self, id_producto):
        if id_producto in self.productos:
            del self.productos[id_producto]
            print("Producto eliminado correctamente.")
        else:
            print("Error: Producto no encontrado.")

    # ==========================================
    # Actualizar cantidad o precio de un producto
    # ==========================================
    def actualizar_producto(self, id_producto, cantidad=None, precio=None):
        if id_producto in self.productos:
            producto = self.productos[id_producto]

            if cantidad is not None:
                producto.set_cantidad(cantidad)

            if precio is not None:
                producto.set_precio(precio)

            print("Producto actualizado correctamente.")
        else:
            print("Error: Producto no encontrado.")

    # ==========================================
    # Buscar productos por nombre
    # Devuelve una lista de coincidencias
    # ==========================================
    def buscar_por_nombre(self, nombre):
        resultados = []
        for producto in self.productos.values():
            if nombre.lower() in producto.get_nombre().lower():
                resultados.append(producto)

        return resultados

    # ==========================================
    # Mostrar todos los productos
    # ==========================================
    def mostrar_inventario(self):
        if not self.productos:
            print("El inventario está vacío.")
        else:
            for producto in self.productos.values():
                print(producto)

    # ==========================================
    # Guardar inventario en archivo JSON
    # Serialización
    # ==========================================
    def guardar_en_archivo(self, ruta):
        datos = {}

        for id_producto, producto in self.productos.items():
            datos[id_producto] = producto.to_dict()

        with open(ruta, "w") as archivo:
            json.dump(datos, archivo, indent=4)

        print("Inventario guardado correctamente.")

    # ==========================================
    # Cargar inventario desde archivo JSON
    # Deserialización
    # ==========================================
    def cargar_desde_archivo(self, ruta):
        try:
            with open(ruta, "r") as archivo:
                datos = json.load(archivo)

                for id_producto, info in datos.items():
                    producto = Producto(
                        id_producto,
                        info["nombre"],
                        info["cantidad"],
                        info["precio"]
                    )
                    self.productos[id_producto] = producto

            print("Inventario cargado correctamente.")

        except FileNotFoundError:
            print("No existe archivo previo. Se iniciará un inventario vacío.")