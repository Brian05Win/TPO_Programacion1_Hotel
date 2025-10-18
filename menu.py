habitaciones = {
    100: {
        "activo": True,
        "tipo": "Simple",
        "piso": 1,
        "precioPorNoche": 25000.0,
        "servicios": {
            "servicio1": "WiFi",
            "servicio2": "",
            "servicio3": "",
            "servicion": ""
        }
    },
    101: {
        "activo": True,
        "tipo": "Doble",
        "piso": 1,
        "precioPorNoche": 38000.0,
        "servicios": {
            "servicio1": "WiFi",
            "servicio2": "Televisión por cable",
            "servicio3": "",
            "servicion": ""
        }
    },
    102: {
        "activo": True,
        "tipo": "Triple",
        "piso": 1,
        "precioPorNoche": 48000.0,
        "servicios": {
            "servicio1": "WiFi",
            "servicio2": "Televisión por cable",
            "servicio3": "Desayuno incluido",
            "servicion": ""
        }
    },
    103: {
        "activo": False,
        "tipo": "Simple",
        "piso": 1,
        "precioPorNoche": 23000.0,
        "servicios": {
            "servicio1": "WiFi",
            "servicio2": "",
            "servicio3": "",
            "servicion": ""
        }
    },
    104: {
        "activo": True,
        "tipo": "Doble",
        "piso": 1,
        "precioPorNoche": 40000.0,
        "servicios": {
            "servicio1": "WiFi",
            "servicio2": "Televisión por cable",
            "servicio3": "",
            "servicion": ""
        }
    },
    105: {
        "activo": True,
        "tipo": "Suite",
        "piso": 1,
        "precioPorNoche": 70000.0,
        "servicios": {
            "servicio1": "WiFi",
            "servicio2": "Televisión por cable",
            "servicio3": "Jacuzzi",
            "servicion": ""
        }
    },
    106: {
        "activo": True,
        "tipo": "Suite Deluxe",
        "piso": 1,
        "precioPorNoche": 90000.0,
        "servicios": {
            "servicio1": "WiFi",
            "servicio2": "Jacuzzi",
            "servicio3": "Desayuno incluido",
            "servicion": "Caja fuerte"
        }
    },
    107: {
        "activo": False,
        "tipo": "Simple",
        "piso": 1,
        "precioPorNoche": 24000.0,
        "servicios": {
            "servicio1": "WiFi",
            "servicio2": "",
            "servicio3": "",
            "servicion": ""
        }
    },
    108: {
        "activo": True,
        "tipo": "Doble",
        "piso": 1,
        "precioPorNoche": 42000.0,
        "servicios": {
            "servicio1": "WiFi",
            "servicio2": "Televisión por cable",
            "servicio3": "Desayuno incluido",
            "servicion": ""
        }
    },
    109: {
        "activo": True,
        "tipo": "Suite Ejecutiva",
        "piso": 1,
        "precioPorNoche": 95000.0,
        "servicios": {
            "servicio1": "WiFi",
            "servicio2": "Jacuzzi",
            "servicio3": "Desayuno buffet",
            "servicion": "Vista panorámica"
        }
    }
}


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


#----------------------------------------------------------
# NUEVAS FUNCIONES
#----------------------------------------------------------
def eliminarCliente(clientes):
    print("---------------------------")
    print("ELIMINAR CLIENTE")
    print("---------------------------")

    dni = int(input("Ingrese el DNI del cliente a eliminar: "))

    if dni not in clientes:
        input("El cliente no existe. Presione ENTER para continuar.")
        return clientes

    while True:
        confirmacion = input(f"¿Confirma eliminar al cliente {clientes[dni]['nombre']} {clientes[dni]['apellido']}? (SI/NO): ").upper()
        if confirmacion == "SI":
            del clientes[dni]
            input("Cliente eliminado correctamente. Presione ENTER para continuar.")
            return clientes
        elif confirmacion == "NO":
            input("Operación cancelada. Presione ENTER para continuar.")
            return clientes
        else:
            print("Opción inválida. Ingrese SI o NO.")


def modificarCliente(clientes):
    print("---------------------------")
    print("MODIFICAR CLIENTE")
    print("---------------------------")

    dni = int(input("Ingrese el DNI del cliente a modificar: "))

    if dni not in clientes:
        input("El cliente no existe. Presione ENTER para continuar.")
        return clientes

    cliente = clientes[dni]

    print(f"\nCliente encontrado: {cliente['nombre']} {cliente['apellido']}")
    print("Deje vacío el campo si no desea modificarlo.\n")

    nuevo_nombre = input(f"Nuevo nombre ({cliente['nombre']}): ")
    if nuevo_nombre != "":
        while nuevo_nombre.isalpha() == False:
            nuevo_nombre = input("Error, ingrese un nombre sin caracteres numéricos: ")
        cliente["nombre"] = nuevo_nombre

    nuevo_apellido = input(f"Nuevo apellido ({cliente['apellido']}): ")
    if nuevo_apellido != "":
        while nuevo_apellido.isalpha() == False:
            nuevo_apellido = input("Error, ingrese un apellido sin caracteres numéricos: ")
        cliente["apellido"] = nuevo_apellido

    nuevo_telefono = input(f"Nuevo teléfono ({cliente['telefono']}): ")
    if nuevo_telefono != "":
        while nuevo_telefono.isnumeric() == False or len(nuevo_telefono) != 10:
            nuevo_telefono = input("Error, ingrese un número de teléfono válido: ")
        cliente["telefono"] = int(nuevo_telefono)

    nuevo_email = input(f"Nuevo email ({cliente['email']}): ")
    if nuevo_email != "":
        valido = 0
        while valido == 0:
            if "@" in nuevo_email:
                partes = nuevo_email.split("@")
                if len(partes) == 2:
                    usuario = partes[0]
                    dominio = partes[1]
                    if "." in dominio and usuario != "" and dominio != "":
                        valido = 1
                        continue
            nuevo_email = input("Error, ingrese un email válido: ")
        cliente["email"] = nuevo_email

    nuevo_estado = input(f"Nuevo estado ({cliente['estado']}): ")
    if nuevo_estado != "":
        cliente["estado"] = nuevo_estado

    nuevo_pago = input(f"Nuevo método de pago ({cliente['Metodo de Pago']}): ")
    if nuevo_pago != "":
        while nuevo_pago != "Efectivo" and nuevo_pago != "Transferencia" and nuevo_pago != "Tarjeta":
            nuevo_pago = input("Error, ingrese un método de pago válido (Efectivo / Transferencia / Tarjeta): ")
        cliente["Metodo de Pago"] = nuevo_pago

    clientes[dni] = cliente
    input("Cliente modificado correctamente. Presione ENTER para continuar.")
    return clientes


#----------------------------------------------------------
# FUNCIONES DE HABITACIONES (idénticas a las tuyas)
#----------------------------------------------------------
def IngresarHabitaciones(habitaciones):
    continuar = 0

    while continuar == 0: 
        numero = int(input("Ingrese número de habitación: "))
        while numero in habitaciones: 
            numero = int(input("Ese numero ya existe, ingrese nuevamente el número de habitación: "))
        
        tipo = input("Ingrese tipo de habitación: ").lower()
        while tipo not in ["simple", "doble", "triple"]:
            tipo = input("Ingrese nuevamente el tipo de habitación: ").lower()
        
        piso = int(input("Ingrese piso de la habitación: "))
        while piso != 1:
            piso = int(input("Ingrese nuevamente piso de la habitación: "))

        estado = input("Ingrese el estado: (activo/inactivo): ").lower()
        while estado not in ["activo", "inactivo"]:
            estado = input("Estado inválido. Ingrese nuevamente: ").lower()
        
        precio = float(input("Ingrese el precio or noche: "))

        servicios = {}
        for i in range(1, 5):
            serv = input(f"Ingrese servicio {i} (dejar vacio si no aplica): ")
            servicios[f"servicio{i}"] = serv 

        habitaciones[numero] = {
            "activo": estado, 
            "tipo": tipo,
            "piso": piso, 
            "precioPorNoche": precio,
            "servicios": servicios
        }

        continuar = int(input("Desea agregar otra habitació?: (0 - si /otro número - no)"))
    
    return habitaciones


def listarHabitaciones(habitaciones):
    print("---------------------------")
    print("LISTADO DE HABITACIONES")
    print("---------------------------")

    if len(habitaciones) == 0:
        input("No hay habitaciones registradas. Presione ENTER para continuar.")
        return

    for numero, datos in habitaciones.items():
        estado = "Activa" if datos["activo"] else "Inactiva"
        print(f"\nHabitación N°: {numero}")
        print(f"  Tipo: {datos['tipo']}")
        print(f"  Piso: {datos['piso']}")
        print(f"  Precio por noche: ${datos['precioPorNoche']:.2f}")
        print(f"  Estado: {estado}")
        print("  Servicios:")

        tiene_servicio = False
        for servicio in datos["servicios"].values():
            if servicio != "":
                print(f"   - {servicio}")
                tiene_servicio = True
        if not tiene_servicio:
            print("   - Ninguno")

    input("\nPresione ENTER para volver al menú.")


def eliminarHabitacion(habitaciones):
    print("---------------------------")
    print("ELIMINAR HABITACIÓN")
    print("---------------------------")

    numero = int(input("Ingrese el número de habitación a eliminar: "))

    if numero not in habitaciones:
        input("La habitación no existe. Presione ENTER para continuar.")
        return habitaciones

    if not habitaciones[numero]["activo"]:
        input("La habitación ya está inactiva. Presione ENTER para continuar.")
        return habitaciones

    while True:
        confirmacion = input(f"¿Confirma eliminar la habitación {numero}? (SI/NO): ").upper()
        if confirmacion in ("SI", "NO"):
            break
        print("Entrada inválida. Ingrese SI para sí o NO para no.")

    if confirmacion == "SI":
        habitaciones[numero]["activo"] = False
        input(f"Habitación {numero} eliminada correctamente. Presione ENTER para continuar.")
    else:
        input("Operación cancelada. Presione ENTER para continuar.")

    return habitaciones


#----------------------------------------------------------------------------------------------
# CUERPO PRINCIPAL
#----------------------------------------------------------------------------------------------
def main():
    clientes = {}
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
            if opcionMenuPrincipal in [str(i) for i in range(0, opciones + 1)]:
                break
            else:
                input("Opción inválida. Presione ENTER para volver a seleccionar.")
        print()

        if opcionMenuPrincipal == "0":
            exit()

        elif opcionMenuPrincipal == "1":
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
                    break

                elif opcionSubmenu == "1":
                    nuevos = agregarCliente()
                    clientes.update(nuevos)
                elif opcionSubmenu == "2":
                    clientes = modificarCliente(clientes)
                elif opcionSubmenu == "3":
                    clientes = eliminarCliente(clientes)
                elif opcionSubmenu == "4":
                    print(clientes)


        elif opcionMenuPrincipal == "2":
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
                    break

                elif opcionSubmenu == "1":
                    IngresarHabitaciones(habitaciones)
                elif opcionSubmenu == "2":
                    print("Funcion para Modificar Habitaciones")
                elif opcionSubmenu == "3":
                    eliminarHabitacion(habitaciones)
                elif opcionSubmenu == "4":
                    listarHabitaciones(habitaciones)


        elif opcionMenuPrincipal == "3":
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
                    break

                elif opcionSubmenu == "1":
                    print("Funcion para el registro de habitaciones")
    

        elif opcionMenuPrincipal == "4":
            while True:
                while True:
                    opciones = 4
                    print()
                    print("---------------------------")
                    print("INFORMES")
                    print("---------------------------")
                    print("[1] Listado de Gestion de Reservas del Mes")
                    print("[2] Resumen Anual de Reservas por Habitacion (cantidades)")
                    print("[3] Resumen Anual de Reservas por Habitacion (pesos)")
                    print("[4] Resumen Anual de Ganancias por Excursiones")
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
                    break

                elif opcionSubmenu == "1":
                    print("Funcion para el listado de gestion")
                elif opcionSubmenu == "2":
                    print("Funcion para el resumen anual de reservas por habitacion (cantidades)")
                elif opcionSubmenu == "3":
                    print("Funcion para el resumen anual de reservas por habitacion (pesos)")
                elif opcionSubmenu == "4":
                    print("Funcion para el resumen anual de ganancias por excursiones")

#----------------------------------------------------------------------------------------------
# EJECUCIÓN
#----------------------------------------------------------------------------------------------
main()
