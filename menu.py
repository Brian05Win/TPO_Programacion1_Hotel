"""
-----------------------------------------------------------------------------------------------
Título:
Fecha:
Autor:

Descripción:

Pendientes:
-----------------------------------------------------------------------------------------------
"""

#----------------------------------------------------------------------------------------------
# MÓDULOS
#----------------------------------------------------------------------------------------------
...



#----------------------------------------------------------------------------------------------
# FUNCIONES
#----------------------------------------------------------------------------------------------
def agregarCliente():
    clientes = {}
    continuar = 0

    while continuar == 0:
        dni = int(input("Ingrese el DNI del cliente: "))
        while dni < 10000000 or dni > 99999999:
            dni = int(input("Error, ingrese el DNI del cliente nuevamente: "))
        nombre = input("Ingrese el nombre: ")
        while nombre.isalpha() == False:
            nombre = input("Error, ingrese un nombre sin caracteres numericos: ")
        apellido = input("Ingrese el apellido: ")
        while apellido.isalpha() == False:
            apellido = input("Error, ingrese1 un apellido sin caracteres numericos: ")
        
        telefono = input("Ingrese el teléfono: ")
        while telefono.isnumeric() == False or len(telefono) != 10:
            telefono = input("Error, ingrese un número de teléfono válido: ")
        telefono = int(telefono)
            
        email = input("Ingrese el email: ")
        valido = 0
        while valido == 0:
            if "@" in email:
                partes = email.split("@")
                if len(partes) == 2:
                    usuario = partes[0]
                    dominio = partes[1]
                    if "." in dominio and usuario != "" and dominio != "":
                        valido = 1
                        continue
            email = input("Error, ingrese un email válido: ")
        estado = input("Ingrese el estado (activo/inactivo): ")

        pago = input("Ingrese el método de pago (Efectivo / Transferencia / Tarjeta): ")
        while pago != "Efectivo" and pago != "Transferencia" and pago != "Tarjeta":
            pago = input("Error, ingrese un método de pago válido (Efectivo / Transferencia / Tarjeta): ")



        clientes[dni] = {
            "nombre": nombre,
            "apellido": apellido,
            "telefono": telefono,
            "email": email,
            "estado": estado,
            "Metodo de Pago": pago
        }
        continuar = int(input("Desea agregar otro cliente? (0 - sí / otro número - no): "))

    return clientes



def IngresarHabitaciones (habitaciones):

    continuar=0

    while continuar == 0: 
        numero= int(input("Ingrese número de habitación: "))
        while numero in habitaciones: 
            numero= int(input("Ese numero ya existe, ingrese nuevamente el número de habitación: "))
        
        tipo= input("Ingrese tipo de habitación: ").lower()
        while tipo not in ["simple", "doble", "triple"]:
            tipo= input("Ingrese nuevamente el tipo de habitación: ").lower()
        
        piso= int(input("Ingrese piso de la habitación: "))
        while piso != 1:
            piso= int(input("Ingrese nuevamente piso de la habitación: "))

        estado = input("Ingrese el estado: (activo/inactivo): ").lower()
        while estado not in ["activo", "inactivo"]:
            estado = input("Estado inválido. Ingrese nuevamente: ").lower()
        

        precio= float(input("Ingrese el precio or noche: "))

        #servicios
        servicios= {}
        for i in range (1,5):
            serv= input(f"Ingrese servicio {i} (dejar vacio si no aplica): ")
            servicios[f"servicio{i}"] = serv 

        habitaciones[numero]= {
            "activo": estado, 
            "tipo" : tipo,
            "piso" : piso, 
            "precioPorNoche": precio,
            "servicios": servicios
        }

        continuar= int(input("Desea agregar otra habitació?: (0 - si /otro número - no)"))
    
    return habitaciones




#----------------------------------------------------------------------------------------------
# CUERPO PRINCIPAL
#----------------------------------------------------------------------------------------------
def main():
    #-------------------------------------------------
    # Inicialización de variables
    #----------------------------------------------------------------------------------------------

    #-------------------------------------------------
    # Bloque de menú
    #----------------------------------------------------------------------------------------------
    while True:
        while True:
            opciones = 5
            print()
            print("---------------------------")
            print("MENÚ PRINCIPAL")
            print("---------------------------")
            print("[1] Gestión de Cliente")
            print("[2] Gestión de Habitaciones")
            print("[3] Gestión de Reservas")
            print("[4] Informes")
            print("---------------------------")
            print("[0] Salir del programa")
            print("---------------------------")
            print()
            
            opcionSubmenu = ""
            opcionMenuPrincipal = input("Seleccione una opción: ")
            if opcionMenuPrincipal in [str(i) for i in range(0, opciones + 1)]:  # Sólo continúa si se elige una opción válida
                break
            else:
                input("Opción inválida. Presione ENTER para volver a seleccionar.")
        print()

        if opcionMenuPrincipal == "0":  # Opción salir del programa
            exit()  # También puede ser sys.exit() (importando sys)

        elif opcionMenuPrincipal == "1":   # Opción 1 del menú principal
            while True:
                while True:
                    opciones = 4
                    print()
                    print("---------------------------")
                    print("GESTIÓN DE CLIENTE")
                    print("---------------------------")
                    print("[1] Ingresar Cliente")
                    print("[2] Modificar Cliente")
                    print("[3] Eliminar Cliente")
                    print("[4] Listado de clientes")
                    print("---------------------------")
                    print("[0] Volver al menú principal")
                    print("---------------------------")
                    print()
                    opcionSubmenu = input("Seleccione una opción: ")
                    if opcionSubmenu in [str(i) for i in range(0, opciones + 1)]:
                        break
                    else:
                        input("Opción inválida. Presione ENTER para volver a seleccionar.")
                print()

                if opcionSubmenu == "0":
                    break  # vuelve al menú principal

                elif opcionSubmenu == "1":
                    clientes = agregarCliente()                
                elif opcionSubmenu == "2":
                    print("Función de baja de cliente (por implementar)")
                elif opcionSubmenu == "3":
                    print("Función de modificación de cliente (por implementar)")
                elif opcionSubmenu == "4":
                    print(clientes)


        elif opcionMenuPrincipal == "2":   # Opción 2 del menú principal
            while True:
                while True:
                    opciones = 4
                    print()
                    print("---------------------------")
                    print("GESTIÓN DE HABITACIONES")
                    print("---------------------------")
                    print("[1] Ingresar Habitaciones")
                    print("[2] Modificar Habitaciones")
                    print("[3] Eliminar Habitaciones")
                    print("[4] Listado de Habitaciones")
                    print("---------------------------")
                    print("[0] Volver al menú principal")
                    print("---------------------------")
                    print()
                    opcionSubmenu = input("Seleccione una opción: ")
                    if opcionSubmenu in [str(i) for i in range(0, opciones + 1)]:
                        break
                    else:
                        input("Opción inválida. Presione ENTER para volver a seleccionar.")
                print()

                if opcionSubmenu == "0":
                    break  # vuelve al menú principal

                elif opcionSubmenu == "1":
                    print("Funcion para Ingresar Habitaciones")
                elif opcionSubmenu == "2":
                    print("Funcion para Modificar Habitaciones")
                elif opcionSubmenu == "3":
                    print("Función para Eliminar Habitaciones")
                elif opcionSubmenu == "4":
                    print("Listado de habitaciones")



        elif opcionMenuPrincipal == "3":   # Opción 3 del menú principal
            while True:
                while True:
                    opciones = 4
                    print()
                    print("---------------------------")
                    print("GESTIÓN DE RESERVAS")
                    print("---------------------------")
                    print("[1] Registro de Reservas")
                    print("[0] Volver al menú principal")
                    print("---------------------------")
                    print()
                    opcionSubmenu = input("Seleccione una opción: ")
                    if opcionSubmenu in [str(i) for i in range(0, opciones + 1)]:
                        break
                    else:
                        input("Opción inválida. Presione ENTER para volver a seleccionar.")
                print()

                if opcionSubmenu == "0":
                    break  # vuelve al menú principal

                elif opcionSubmenu == "1":
                    print("Funcion para el registro de habitaciones")
    

    
        elif opcionMenuPrincipal == "4":   # Opción 2 del menú principal
            while True:
                while True:
                    opciones = 4
                    print()
                    print("---------------------------")
                    print("INFORMES")
                    print("---------------------------")
                    print("[1] Listado de Gestion de Resvas del Mes")
                    print("[2] Resumen Anual de Reservas por Habitacion (cantidades)")
                    print("[3] Resumen Anual de Reservas por Habitacion (pesos)")
                    print("[4] Resumen Anual de Ganancias por Excusiones")
                    print("---------------------------")
                    print("[0] Volver al menú principal")
                    print("---------------------------")
                    print()
                    opcionSubmenu = input("Seleccione una opción: ")
                    if opcionSubmenu in [str(i) for i in range(0, opciones + 1)]:
                        break
                    else:
                        input("Opción inválida. Presione ENTER para volver a seleccionar.")
                print()

                if opcionSubmenu == "0":
                    break  # vuelve al menú principal

                elif opcionSubmenu == "1":
                    print("Funcion para el listado de gestion")
                elif opcionSubmenu == "2":
                    print("Funcion para el resumen anual de reservas por habitacion (cantidades)")
                elif opcionSubmenu == "3":
                    print("Función para el resumen anual de reservas por habitacion (pesos) ")
                elif opcionSubmenu == "4":
                    print("Resumen anual de ganancias por excursiones")



#----------------------------------------------------------------------------------------------
# EJECUCIÓN DEL PROGRAMA
#----------------------------------------------------------------------------------------------
if __name__ == "__main__":
    main()

