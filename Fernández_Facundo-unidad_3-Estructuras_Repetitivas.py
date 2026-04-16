#Ejemplo para poder probar lo de commit
#Ejercicio 1:
total_sin_descuentos = 0
total_con_descuentos = 0.0

nombre = input("Ingrese el nombre del cliente: ")
while not nombre.isalpha():
    if nombre == "":
        print("Error: el nombre no puede estar vacio.")
    else:
        print("Error: el nombre solo puede contener letras.")
    nombre = input("ingrese su nombre: ")

cantidad_producto = input("ingrese la cantidad de productos a comprar: ")
while not cantidad_producto.isdigit() or int(cantidad_producto) <= 0:
    print("Error: ingrese un numero entero positivo")
    cantidad_producto = input("Ingrese la cantidad de productos a comprar: ")

cantidad = int(cantidad_producto)

for i in range(1, cantidad + 1):
    precio_input = input(f"Producto {i} / precio: ")
    while not precio_input.isdigit() or int(precio_input) <= 0:
        print("Error: ingrese un numero entero positivo")
        precio_input = input(f"producto {i} / precio: ")
    
    precio = int(precio_input)
    
    descuento = input("¿Tiene descuento? (S/N): ").upper()
    while descuento not in ["S", "N"]:
        print("Error: ingrese S o N.")
        descuento = input("¿Tiene descuento? (S/N): ").upper()

    total_sin_descuentos += precio
    if descuento == "S":
        total_con_descuentos += precio * 0.9 
    else:
        total_con_descuentos += precio

ahorro = total_sin_descuentos - total_con_descuentos
promedio = total_con_descuentos / cantidad

print(f"Resumen para: {nombre}")
print(f"Total sin descuentos: ${total_sin_descuentos}")
print(f"Total con descuentos: ${total_con_descuentos:.2f}")
print(f"Ahorro total: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")

#ejercio 2:
usuario_correcto = "alumno"
clave_correcta = "python123"
max_intentos = 3
acceso = False

for intento in range(1, max_intentos + 1):
    print(f"\nIntento {intento}/{max_intentos}")
    usuario = input("Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido.")
        acceso = True
        break
    else:
        print("Error: las credenciales son incorrectas.")

if not acceso:
    print("\nCuenta bloqueada.")
else:
    while True:
        print("\n(1) Estado\n(2) Cambiar clave\n(3) Frase motivacional\n(4) Salir")
        opcion = input("Elija una opcion: ")

        if not opcion.isdigit():
            print("Error: ingrese un numero valido.")
            continue
        
        opcion = int(opcion)
        
        if opcion < 1 or opcion > 4:
            print("Error: ingrese un numero dentro del rango (1-4).")
        
        elif opcion == 1:
            print("Estado: Inscripto")

        elif opcion == 2:
            while True:
                nueva_clave = input("Ingrese una nueva clave (min. 6 caracteres): ")
                if len(nueva_clave) < 6:
                    print("Error: el minimo es de 6 caracteres.")
                    continue
                
                confirmacion = input("Confirmar clave: ")
                if nueva_clave == confirmacion:
                    clave_correcta = nueva_clave
                    print("Clave actualizada con exito.")
                    break
                else:
                    print("Error: las claves no coinciden.")
        
        elif opcion == 3:
            print("Frase: Enfrenta tus miedos y arriesgate.")
        
        elif opcion == 4:
            print("Saliendo del sistema...")
            break

#ejercicio 3:
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""

operador = input("Ingrese nombre del operador: ")
while operador == "" or not operador.isalpha():
    operador = input("Error: El nombre debe contener solo letras. Reintente: ")

opcion = ""
while opcion != "5":
    print(f"\n--- Agenda de: {operador} ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del dia")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    
    opcion = input("Opcion: ")
    
    if not opcion.isdigit():
        print("Error: ingrese un numero valido.")
        continue 
    
    if not (1 <= int(opcion) <= 5):
        print("Error: opcion fuera de rango.")
        continue

    if opcion == "1":
        dia = input("Elegir dia (1=Lunes, 2=Martes): ")
        while dia not in ["1", "2"]:
            dia = input("Error: ingrese 1 o 2: ")
        
        paciente = input("Nombre del paciente: ")
        while not paciente.isalpha() or paciente == "":
            paciente = input("Error: el nombre debe ser escrito solo letras: ")
            
        if dia == "1":
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print(f"Error: {paciente} ya tiene un turno este dia.")
            elif lunes1 == "": 
                lunes1 = paciente
                print("Reservado en Lunes 1")
            elif lunes2 == "": 
                lunes2 = paciente
                print("Reservado en Lunes 2")
            elif lunes3 == "": 
                lunes3 = paciente
                print("Reservado en Lunes 3")
            elif lunes4 == "": 
                lunes4 = paciente
                print("Reservado en Lunes 4")
            else: 
                print("No hay cupos disponibles el Lunes.")
        else:
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print(f"Error: {paciente} ya tiene un turno este dia.")
            elif martes1 == "": 
                martes1 = paciente
                print("Reservado en Martes 1")
            elif martes2 == "": 
                martes2 = paciente
                print("Reservado en Martes 2")
            elif martes3 == "": 
                martes3 = paciente
                print("Reservado en Martes 3")
            else: 
                print("No hay cupos disponibles el Martes.")

    elif opcion == "2":
        dia = input("Dia (1=Lunes, 2=Martes): ")
        paciente = input("Nombre del paciente a cancelar: ")
        
        cancelado = False
        if dia == "1":
            if lunes1 == paciente: lunes1 = ""; cancelado = True
            elif lunes2 == paciente: lunes2 = ""; cancelado = True
            elif lunes3 == paciente: lunes3 = ""; cancelado = True
            elif lunes4 == paciente: lunes4 = ""; cancelado = True
        else:
            if martes1 == paciente: martes1 = ""; cancelado = True
            elif martes2 == paciente: martes2 = ""; cancelado = True
            elif martes3 == paciente: martes3 = ""; cancelado = True
            
        if cancelado: 
            print(f"Turno de {paciente} cancelado.")
        else: 
            print("Paciente no encontrado.")

    elif opcion == "3":
        dia = input("Agenda de (1=Lunes, 2=Martes): ")
        if dia == "1":
            print(f"Turno 1: {lunes1 if lunes1 != '' else '(libre)'}")
            print(f"Turno 2: {lunes2 if lunes2 != '' else '(libre)'}")
            print(f"Turno 3: {lunes3 if lunes3 != '' else '(libre)'}")
            print(f"Turno 4: {lunes4 if lunes4 != '' else '(libre)'}")
        else:
            print(f"Turno 1: {martes1 if martes1 != '' else '(libre)'}")
            print(f"Turno 2: {martes2 if martes2 != '' else '(libre)'}")
            print(f"Turno 3: {martes3 if martes3 != '' else '(libre)'}")

    elif opcion == "4":
        occ_lunes = 0
        if lunes1 != "": occ_lunes += 1
        if lunes2 != "": occ_lunes += 1
        if lunes3 != "": occ_lunes += 1
        if lunes4 != "": occ_lunes += 1
        
        occ_martes = 0
        if martes1 != "": occ_martes += 1
        if martes2 != "": occ_martes += 1
        if martes3 != "": occ_martes += 1
        
        print(f"Lunes: {occ_lunes} ocupados, {4 - occ_lunes} disponibles.")
        print(f"Martes: {occ_martes} ocupados, {3 - occ_martes} disponibles.")
        
        if occ_lunes > occ_martes: 
            print("Dia con mas turnos: Lunes")
        elif occ_martes > occ_lunes: 
            print("Dia con mas turnos: Martes")
        else: 
            print("Ambos dias tienen la misma cantidad de ocupacion.")

print("Cerrando sistema...")

#ejercicio 4:
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidas = 0

nombre = input("ingresa tu nombre agente: ")
while not nombre.isalpha():
    print("solo letras por favor")
    nombre = input("ingresa tu nombre agente: ")

print("hola agente " + nombre)
print("tenes que abrir 3 cerraduras sin quedarte sin energia ni tiempo")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not (alarma and tiempo <= 3):

    print("")
    print("energia: " + str(energia) + " tiempo: " + str(tiempo) + " cerraduras: " + str(cerraduras_abiertas) + "/3")
    if alarma == True:
        print("ALARMA ACTIVADA")
    print("codigo parcial: " + codigo_parcial)
    print("")
    print("1) forzar cerradura")
    print("2) hackear panel")
    print("3) descansar")

    opcion = input("que haces: ")

    if not opcion.isdigit():
        print("ingresa un numero")
    elif int(opcion) < 1 or int(opcion) > 3:
        print("solo del 1 al 3")
    else:
        opcion = int(opcion)

        if opcion == 1:
            energia = energia - 20
            tiempo = tiempo - 2
            forzar_seguidas = forzar_seguidas + 1

            if forzar_seguidas >= 3:
                print("se trabo la cerradura, se activo la alarma")
                alarma = True
                forzar_seguidas = 0
            else:
                if energia < 40:
                    print("energia baja, cuidado")
                    riesgo = input("ingresa un numero del 1 al 3: ")
                    while not riesgo.isdigit() or int(riesgo) < 1 or int(riesgo) > 3:
                        print("tiene que ser 1, 2 o 3")
                        riesgo = input("ingresa un numero del 1 al 3: ")
                    riesgo = int(riesgo)
                    if riesgo == 3:
                        print("mala suerte, se activo la alarma")
                        alarma = True
                    else:
                        cerraduras_abiertas = cerraduras_abiertas + 1
                        print("abriste una cerradura! van " + str(cerraduras_abiertas) + "/3")
                else:
                    cerraduras_abiertas = cerraduras_abiertas + 1
                    print("abriste una cerradura! van " + str(cerraduras_abiertas) + "/3")

        elif opcion == 2:
            energia = energia - 10
            tiempo = tiempo - 3
            forzar_seguidas = 0

            print("hackeando...")
            paso = 1
            while paso <= 4:
                codigo_parcial = codigo_parcial + "A"
                print("paso " + str(paso) + " codigo: " + codigo_parcial)
                paso = paso + 1

            if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
                cerraduras_abiertas = cerraduras_abiertas + 1
                print("codigo completo! cerradura abierta, van " + str(cerraduras_abiertas) + "/3")

        elif opcion == 3:
            forzar_seguidas = 0
            tiempo = tiempo - 1
            if alarma == True:
                energia = energia - 10
                print("la alarma te drena energia, perdiste 10 de energia extra")
            else:
                energia = energia + 15
                if energia > 100:
                    energia = 100
                print("descansaste, energia ahora: " + str(energia))

if cerraduras_abiertas == 3:
    print("")
    print("GANASTE agente " + nombre + "!")
    print("abriste la boveda")
elif alarma == True and tiempo <= 3:
    print("")
    print("perdiste, el sistema se bloqueo por la alarma")
elif energia <= 0:
    print("")
    print("perdiste, te quedaste sin energia")
elif tiempo <= 0:
    print("")
    print("perdiste, se acabo el tiempo")

#ejercicio 5:
nombre_gladiador=input("ingrese el nombre del gladiador: ").strip().upper()

while not nombre_gladiador.isalpha():
    print("error, solo se permiten letras")
    nombre_gladiador=input("ingrese el nombre del gladiador: ").strip().upper()

vida_gladiador= 100
vida_enemigo= 100
pociones_vida= 3
danio_base_gladiador= 15
danio_base_enemigo= 12
turno_gladiador= True

while vida_enemigo >0 and vida_gladiador>0:
    if turno_gladiador:
        print ("Turno de Gladiador")
        print(f"El gladiador {nombre_gladiador} tiene {vida_gladiador} puntps de vida.")
        print(f"El enemigo tiene {vida_enemigo}puntos de vida")
        print(f"te quedan {pociones_vida} pociones de vida")
        while True:
            print('''
                1. Ataque Pesado
                2. Ráfaga Veloz
                3. Curar
               ''')
            opcion=input("Elegi una opcion de accion: ")

            match opcion:
                case "1":
                    danio=danio_base_gladiador
                    if vida_enemigo<20:
                        danio=danio*1.5
                    vida_enemigo=vida_enemigo-danio
                    print(f"¡Diste un ataque al enemigo por {danio} puntos de daño!")
                    break
                case "2":
                    for i in range(3):
                        vida_enemigo-=5
                        print("> Golpe conectado por 5 de daño")
                    break
                case "3":
                    if pociones_vida>0:
                        vida_gladiador+=30
                        pociones_vida-=1
                        print("Te has curado")
                    else:
                        print("¡No quedan pociones!")
                        print("Perdiste tu turno")
                    break
                case _:
                    print("El valor ingresado es invalido, intente de nuevo")
        turno_gladiador=False
    else:
        vida_gladiador-=danio_base_enemigo
        print ("¡El enemigo te ataco por 12 puntos de daño!")
        turno_gladiador=True

if vida_gladiador>0:
    print(f"¡VICTORIA! {nombre_gladiador} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")