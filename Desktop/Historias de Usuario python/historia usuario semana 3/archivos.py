

import csv

def guardar_csv(inventario, ruta, incluir_header=True):           #Guarda el inventario en un archivo CSV 
    if not inventario:
        print("No se puede guardar: el inventario está vacío ")
        return

    try:
        with open(ruta, "w", newline="", encoding="utf-8") as archivo:
            writer = csv.writer(archivo)

            if incluir_header:
                writer.writerow(["nombre", "precio", "cantidad"])

            for p in inventario:
                writer.writerow([p["nombre"], p["precio"], p["cantidad"]])

        print(f"\nInventario guardado en: {ruta}\n")

    except PermissionError:
        print("Error: no tienes permiso para escribir en esa ubicación")

    except Exception as e:
        print(f"Error desconocido al guardar: {e}")


def cargar_csv(ruta):              

    productos = []
    errores = 0

    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            reader = csv.reader(archivo)
            encabezado = next(reader, None)

            # Validar encabezado correcto
            if encabezado != ["nombre", "precio", "cantidad"]:
                print("Error: el CSV no tiene el encabezado correcto")
                return [], 0

            for fila in reader:
                if len(fila) != 3:
                    errores += 1
                    continue

                nombre, precio, cantidad = fila

                try:
                    precio = float(precio)
                    cantidad = int(cantidad)

                    if precio < 0 or cantidad < 0:
                        errores += 1
                        continue

                    productos.append({
                        "nombre": nombre,
                        "precio": precio,
                        "cantidad": cantidad
                    })

                except ValueError:
                    errores += 1
                    continue

        return productos, errores

    except FileNotFoundError:
        print("Error: archivo no encontrado")
        return [], 0

    except UnicodeDecodeError:
        print("Error: el archivo no tiene un formato de texto válido")
        return [], 0

    except Exception as e:
        print(f" Error desconocido al cargar: {e}")
        return [], 0
