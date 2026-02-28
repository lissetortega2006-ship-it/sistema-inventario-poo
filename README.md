Sistema Avanzado de Gestión de Inventario

En este proyecto se desarrolló un sistema avanzado de gestión de inventarios utilizando Python y aplicando los principios de la Programación Orientada a Objetos (POO).

El objetivo principal fue diseñar una aplicación capaz de administrar productos de una tienda de manera eficiente, organizada y con almacenamiento persistente de la información.
 Decisiones de Diseño y Uso de POO
Para estructurar correctamente el programa, se dividió el sistema en dos clases principales:
Clase Producto
Esta clase representa cada producto del inventario.
Se aplicó el principio de encapsulamiento, utilizando atributos privados y métodos getters y setters para controlar el acceso y modificación de los datos.
Esto permite:
Proteger la información interna del objeto.
Validar que la cantidad y el precio no sean negativos.
Mantener una estructura organizada y clara.
Además, se implementó el método to_dict() para facilitar la conversión del objeto a formato diccionario, lo cual es necesario para guardarlo en un archivo JSON.
Clase Inventario
Esta clase se encarga de gestionar todos los productos.
Se decidió utilizar un diccionario como estructura principal de almacenamiento, donde:
La clave es el ID del producto.
El valor es el objeto Producto.
Esta decisión se tomó porque el diccionario permite búsquedas rápidas y eficientes, lo cual optimiza operaciones como agregar, eliminar y actualizar productos.
También se implementaron métodos para:
Añadir productos.
Eliminar productos por ID.
Actualizar cantidad y precio.
Buscar productos por nombre.
Mostrar el inventario completo.
Calcular el valor total del inventario.
Uso de Colecciones
El sistema utiliza diferentes colecciones para gestionar la información:
Diccionario: Permite almacenar y acceder rápidamente a los productos por su ID.
Lista: Se utiliza al buscar productos por nombre, devolviendo una colección de resultados coincidentes.
JSON: Se utiliza como formato estructurado para guardar los datos en un archivo.
La elección de estas colecciones se realizó considerando eficiencia, organización y facilidad de mantenimiento.
Implementación del Almacenamiento en Archivos
Para garantizar la persistencia de datos, se implementó el uso de un archivo inventario.json.
El sistema realiza dos procesos fundamentales:
 Conversión de los objetos Producto en diccionarios para poder almacenarlos en formato JSON.
Deserialización: Lectura del archivo JSON y reconstrucción de los objetos Producto al iniciar el programa.
Esto permite que la información del inventario no se pierda al cerrar la aplicación y se mantenga disponible en futuras ejecuciones.
 Pruebas del Sistema
Se realizaron pruebas completas de todas las funcionalidades:
Registro de nuevos productos.
Actualización de datos.
Eliminación de productos.
Búsqueda por nombre.
Verificación de guardado y carga automática del archivo.
Validación de entradas incorrectas.
Todas las funcionalidades fueron verificadas para asegurar su correcto funcionamiento.
Organización del Proyecto
El proyecto fue organizado en carpetas separadas para mantener una estructura clara:
modelos/ → Contiene la clase Producto.
servicios/ → Contiene la clase Inventario.
datos/ → Contiene el archivo JSON de almacenamiento.
main.py → Archivo principal que ejecuta el sistema.
Esta organización permite una mejor mantenibilidad y separación de responsabilidades.
Conclusión
Este proyecto demuestra la aplicación práctica de conceptos avanzados de Python, incluyendo Programación Orientada a Objetos, uso eficiente de estructuras de datos y persistencia de información.
La implementación refleja una estructura modular, organizada y funcional, adecuada para el desarrollo de aplicaciones reales.