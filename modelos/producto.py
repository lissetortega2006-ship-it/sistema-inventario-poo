# ============================================
# Clase Producto
# Representa un producto dentro del inventario
# ============================================

class Producto:
    
    # Constructor: se ejecuta cuando se crea un nuevo objeto Producto
    # Inicializa los atributos básicos del producto
    def __init__(self, id_producto, nombre, cantidad, precio):
        # Atributos privados (encapsulamiento)
        # Se usa doble guión bajo para proteger los datos
        self.__id = id_producto
        self.__nombre = nombre
        self.__cantidad = cantidad
        self.__precio = precio

    # ==============================
    # MÉTODOS GET (Obtener valores)
    # ==============================

    # Devuelve el ID del producto
    def get_id(self):
        return self.__id

    # Devuelve el nombre del producto
    def get_nombre(self):
        return self.__nombre

    # Devuelve la cantidad disponible
    def get_cantidad(self):
        return self.__cantidad

    # Devuelve el precio del producto
    def get_precio(self):
        return self.__precio


    # ==============================
    # MÉTODOS SET (Modificar valores)
    # ==============================

    # Modifica el nombre del producto
    def set_nombre(self, nombre):
        self.__nombre = nombre

    # Modifica la cantidad (validando que no sea negativa)
    def set_cantidad(self, cantidad):
        if cantidad >= 0:
            self.__cantidad = cantidad
        else:
            print("Error: La cantidad no puede ser negativa.")

    # Modifica el precio (validando que no sea negativo)
    def set_precio(self, precio):
        if precio >= 0:
            self.__precio = precio
        else:
            print("Error: El precio no puede ser negativo.")


    # ==========================================
    # Método para convertir el objeto a diccionario
    # Esto permite guardar el producto en un archivo JSON
    # ==========================================
    def to_dict(self):
        return {
            "nombre": self.__nombre,
            "cantidad": self.__cantidad,
            "precio": self.__precio
        }


    # ==========================================
    # Método especial para mostrar el producto
    # cuando se imprime en pantalla
    # ==========================================
    def __str__(self):
        return f"ID: {self.__id} | Nombre: {self.__nombre} | Cantidad: {self.__cantidad} | Precio: ${self.__precio}"