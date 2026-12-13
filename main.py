from propiedades import (registrar_propiedad, mostrar_propiedades, modificar_propiedad,
                         cambiar_estado, dar_de_baja)
from busquedas import buscar_propiedades
from estadisticas import mostrar_estadisticas
from almacenamiento import cargar_propiedades, guardar_propiedades



def main():
    propiedades = cargar_propiedades()
    while True:
        print("""
===== GESTIÓN DE ALQUILERES =====
1. Registrar propiedad
2. Ver todas las activas
3. Ver disponibles
4. Buscar propiedades
5. Modificar propiedad
6. Cambiar estado
7. Dar de baja
8. Ver estadísticas
0. Salir""")
        opcion = input("Opción: ").strip()
        if opcion == "1":
            registrar_propiedad(propiedades)
            guardar_propiedades(propiedades)
        elif opcion == "2":
            mostrar_propiedades(propiedades)
        elif opcion == "3":
            mostrar_propiedades(propiedades, solo_disponibles=True)
        elif opcion == "4":
            buscar_propiedades(propiedades)
        elif opcion == "5":
            modificar_propiedad(propiedades)
            guardar_propiedades(propiedades)
        elif opcion == "6":
            cambiar_estado(propiedades)
            guardar_propiedades(propiedades)
        elif opcion == "7":
            dar_de_baja(propiedades)
            guardar_propiedades(propiedades)
        elif opcion == "8":
            mostrar_estadisticas(propiedades)
        elif opcion == "0":
            guardar_propiedades(propiedades)
            break
        else:
            print("Opción inválida. Elegí un número del 0 al 8.")


if __name__ == "__main__":
    main()
