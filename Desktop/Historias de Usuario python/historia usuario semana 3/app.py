from servicios import *
from archivos import guardar_csv, cargar_csv

inventario = []

def menu():
    while True:
        print("""
 MENÚ PRINCIPAL 
1. Agregar producto
2. Mostrar inventario
3. Buscar producto
4. Actualizar producto
5. Eliminar producto
6. Estadísticas
7. Guardar CSV
8. Cargar CSV
9. Salir
""")

        opcion = input("Elige una opción (1-9): ")

        if opcion == "1":
            nombre = input("Nombre del Producto: ")
            try:
                precio = float(input("Precio unitario del producto: "))
                cantidad = int(input("Cantidad: "))
                if precio < 0 or cantidad < 0:
                    print("Error: valores no pueden ser negativos.")
                    continue
            except:
                print("Error: ingresa números válidos ")
                continue

            agregar_producto(inventario, nombre, precio, cantidad)
            print("Producto agregado correctamente")

        elif opcion == "2":
            mostrar_inventario(inventario)

        elif opcion == "3":
            nombre = input("Nombre a buscar: ")
            p = buscar_producto(inventario, nombre)
            if p:
                print(f"Encontrado: {p}")
            else:
                print("Producto no encontrado")

        elif opcion == "4":
            nombre = input("Nombre del producto a actualizar: ")
            p = buscar_producto(inventario, nombre)
            if not p:
                print("No existe ese producto")
                continue

            try:
                nuevo_precio = input("Nuevo precio (Enter para no cambiar): ")
                nueva_cantidad = input("Nueva cantidad (Enter para no cambiar): ")

                nuevo_precio = float(nuevo_precio) if nuevo_precio else None
                nueva_cantidad = int(nueva_cantidad) if nueva_cantidad else None

            except:
                print("Error: ingresa valores válidos.")
                continue

            actualizar_producto(inventario, nombre, nuevo_precio, nueva_cantidad)
            print("Producto actualizado")

        elif opcion == "5":
            nombre = input("Nombre del producto a eliminar: ")
            if eliminar_producto(inventario, nombre):
                print("Producto eliminado")
            else:
                print("No existe ese producto")

        elif opcion == "6":
            est = calcular_estadisticas(inventario)
            if not est:
                print("Inventario vacío ")
            else:
                print("    ESTADÍSTICAS  ")
                print(f"Unidades totales: {est['unidades_totales']} ")
                print(f"Valor total del inventario: {est['valor_total']} ")
                print(f"Producto más caro: {est['producto_mas_caro']} ")
                print(f"Producto con mayor stock: {est['producto_mayor_stock']}  ")

        elif opcion == "7":
            ruta = input("Ruta para guardar CSV: ")
            guardar_csv(inventario, ruta)

        elif opcion == "8":
            ruta = input("Ruta del archivo CSV a cargar: ")
            nuevos, errores = cargar_csv(ruta)

            if not nuevos:
                continue

            decision = input("¿Sobrescribir inventario actual? (S/N): ").upper()

            if decision == "S":
                inventario.clear()
                inventario.extend(nuevos)
                print("Inventario sobrescrito")

            else:
                print(" Fusionando inventarios  ")
                for p in nuevos:
                    existente = buscar_producto(inventario, p["nombre"])
                    if existente:
                        existente["cantidad"] += p["cantidad"]
                        existente["precio"] = p["precio"]
                    else:
                        inventario.append(p)

            print(f" Productos cargados: {len(nuevos)}")
            print(f"Filas inválidas omitidas: {errores}  ")

        elif opcion == "9":
            print("Saliendo del programa ")
            break

        else:
            print(" Opción inválida ")


if __name__ == "__main__":
    menu()
