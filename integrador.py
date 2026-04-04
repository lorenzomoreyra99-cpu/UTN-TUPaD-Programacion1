#TP integrador repetitivas ejercicio 1

nombre = input("Ingrese su nombre: ").strip()

while not nombre.isalpha() or nombre == "" :
    nombre = input("Ingrese su nombre (solo letras): ")
print("Nombre ingresado correctamente")

cant_productos = input("Ingrese la cantidad de productos: ").strip()
cant_productos_int = int(cant_productos)

while not cant_productos.isdigit() or (cant_productos_int) == 0:
    cant_productos = input("Ingrese un numero entero positivo mayor a 0: ")

total_con_descuento=0 
total_sin_descuento=0

for i in range(1,(cant_productos_int)+1):
        precio = input(f"Ingrese el precio del producto {i}: ")
        while not precio.isdigit() or int(precio) == 0:
            precio_=input("El precio debe ser un numero mayor a 0: ")
        precio_int = int(precio)
        total_sin_descuento += precio_int
        
        
        descuento = input(f"Ingrese si tiene o no descuento el producto {i} (S/N): ").strip().lower()
        while descuento != "s" and descuento != "n":
             descuento=input("Ingrese S o N: ").lower()
        if descuento == ("s").lower():
            total_con_descuento += precio_int * 0.9
        else:
             total_con_descuento += precio_int 
        

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cant_productos_int

print("-------------------")
print(f"Cliente: {nombre}")
print(f"Cantidad de productos: {cant_productos}")
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento}")
print(f"Ahorro total: ${ahorro}")
print(f"Promedio por producto: $ {promedio:.2f}")

#Ejercicio2

usuario_correcto = "alumno"
clave_correcta= "python123"


for i in range(3):
    usuario=input("Ingrese un usuario: ")
    clave = input("Ingrese una clave: ")
    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso conCedido")
        break
    else:
        print("Ingrese un usuario y clave valida")

else:
    print("Acceso bloqueado")


while True:
    print("Ingrese: 1 para ver el estado de la inscripcion, 2 para cambiar la clave, 3 para ver frase motivacional y 4 para salir")
    numero =input("Ingrese una opcion: ")
    while not numero.isdigit() or int(numero) < 1 or int(numero) > 4:
        numero=input("Ingrese una opcion valida: ")
    numero_int = int(numero)
    if numero_int == 1:
        print("Estado: INSCRIPTO")
    elif numero_int == 2:
        nueva_clave = input("Ingrese un nueva clave (minimo 6 caracteres): ")
        coincidir_clave = input("Confirme la nueva clave: ")
        while nueva_clave != coincidir_clave and len(nueva_clave) <6:
            print("Las claves no coicicen!")
            nueva_clave = input("Ingrese un nueva clave: ")
            coincidir_clave = input("Confirme la nueva clave: ")
            clave_aceptada = nueva_clave
    elif numero_int == 3:
        print("Vas a lograr lo que te proponas!")
    elif numero_int == 4:
        print("Abandonando menu")
        break  

#Ejercicio 3

nombre = input("Ingrese su nombre: ")

while not nombre.isalpha():
    nombre = input("Ingrese solo letras: ")

lunes1=""
lunes2=""
lunes3=""
lunes4=""
martes1=""
martes2=""
martes3=""

while True:
    print("Bienvenidos al menú. Elija una opción:")
    print("1) Reservar turno")
    print("2) Cancelar turno")
    print("3) Ver agenda del dia")
    print("4) Ver resumen general")
    print("5) Cerrar sistema")
    numero =input("Ingrese una opcion: ")
    numero_int = int(numero)
    while not numero.isdigit() or numero_int < 1 or numero_int > 5:
        numero=input("Ingrese una opcion valida: ")
    if numero_int == 1:
        dia = input("Elija 1(LUNES) o 2(MARTES): ")
        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            dia=input("Ingrese 1(LUNES) o 2(MARTES)")
        dia_int=int(dia)
        paciente=input("Ingrese nombre del paciente: ")
        while not paciente.isalpha():
            paciente=input("Ingrese solo letras: ")
        if dia_int == 1:
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print("Ya tiene turno el lunes")
            else:
                if lunes1 == "":
                    lunes1=paciente
                elif lunes2 == "":
                    lunes2=paciente
                elif lunes3 == "":
                    lunes3=paciente
                elif lunes4 == "":
                    lunes4=paciente
        if dia_int == 2:
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print("Ya tiene turno el martes")
            else:
                if martes1 == "":
                    martes1=paciente
                elif martes2 == "":
                    martes2=paciente
                elif martes3 == "":
                    martes3=paciente
                else:
                    print("No hay turnos disponibles")
    
    elif numero_int == 2:
        cancelar_cita = input("Ingrese el dia que tenia reservado: 1(Lunes) 2(Martes)")
        while not cancelar_cita.isdigit() or int(cancelar_cita) < 1 or int(cancelar_cita) > 2:
            cancelar_cita=input("Ingrese 1(LUNES) o 2(MARTES)")
        paciente_cancelado=input("Ingrese nombre del paciente: ")
        while not paciente_cancelado.isalpha():
            paciente_cancelado=input("Ingrese solo letras: ")
        if cancelar_cita == 1:
            if lunes1 == paciente_cancelado:
                lunes1=""
            elif lunes2 == paciente_cancelado:
                lunes2=""
            elif lunes3 == paciente_cancelado:
                lunes3=""
            elif lunes4 == paciente_cancelado:
                lunes4 = ""
            else:
                print("No existe")
            if cancelar_cita == 2:
                if martes1 == paciente_cancelado:
                    martes1=""
                if martes2 == paciente_cancelado:
                    martes2 = ""
                if martes3 == paciente_cancelado:
                    martes3=""
                else: 
                    print("No exsite")
        if paciente_cancelado == paciente:
            print("Turno cancelado")
    elif numero_int == 3:
        print("Agenda del día")
        agenda=input("1 para ver la agenda del LUNES, 2 para ver la angenda del MARTES: ")
        while not agenda.isdigit() or int(agenda) < 1 or int(agenda) > 2:
            agenda=input("Ingrese 1(LUNES) o 2(MARTES)")
        if agenda == "1":
            print(f"1: {lunes1 or 'libre'}")
            print(f"2: {lunes2 or 'libre'}")
            print(f"3: {lunes3 or 'libre'}")
            print(f"4: {lunes4 or 'libre'}")
        else:
            print(f"1: {martes1 or 'libre'}")
            print(f"2: {martes2 or 'libre'}")
            print(f"3: {martes3 or 'libre'}")
    elif numero_int == 4:
        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "": ocupados_lunes += 1
        if lunes2 != "": ocupados_lunes += 1
        if lunes3 != "": ocupados_lunes += 1
        if lunes4 != "": ocupados_lunes += 1
        if martes1 != "": ocupados_martes += 1
        if martes2 != "": ocupados_martes += 1
        if martes3 != "": ocupados_martes += 1

        libres_lunes = 4 - ocupados_lunes
        libres_martes = 3 - ocupados_martes

        print(f"Lunes: {ocupados_lunes} ocupados, {libres_lunes} libres")
        print(f"Martes: {ocupados_martes} ocupados, {libres_martes} libres")

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Empate")
    elif numero_int == 5:
        print("Cerrando el menú")
        break

#Ejercicio 4

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_cerradura=0

nombre_agente = input("Ingrese el nombre de su agente: ")
while not nombre_agente.isalpha():
    nombre_agente=input("Ingrese solo letras: ")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not alarma:
    print(f"Energia actual {energia}, tiempo actual {tiempo} y cerraduras abiertas {cerraduras_abiertas}")
    
    print("Opcion 1) Forzar cerradura:-20 de energia, -2 de tiempo")
    print("Opcion 2) Hackear panel: -10 de energia, -3 de tiempo")
    print("Opcion 3) Descansar: +15 de energia(max 100), -1 de tiempo, si alamra ON: -10 de energia")
    opcion = input("Elija una opcion: ")
    opcion_int=int(opcion)
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        opcion_int = input("Elija una opcion valida: ")
    if opcion_int == 1:
        energia -= 20
        tiempo -= 2
        forzar_cerradura += 1
        if energia < 40:
            print("Riesgo de alarma")
            numero = input("Elija un numero 1-3")
            while not numero.isdigit() or int(numero) < 1 or int(numero) >3:
                numero=input("Ingrese un numero valido")
            if numero == 3:
                alarma=True
                print("Alarma activada")
            else:
                print("Abriste una cerradura")
                cerraduras_abiertas += 1
        if forzar_cerradura >= 3:
            print("La cerradura se trabó")
            break
    elif opcion_int == 2:
        energia -= 10
        tiempo -= 3
        for i in range (4):
            print(f"{i+1}/4 completado")
            codigo_parcial += "A"
        if len(codigo_parcial) >= 8:
            print("Has abierto una cerradura")
    elif opcion_int == 3:
        energia += 15
        if energia > 100:
            energia = 100
        tiempo -=1
        if alarma:
            energia-=10
if cerraduras_abiertas == 3:
    print("VICTORIA")
if energia <= 0 or tiempo <= 0:
    print("DERROTA")
if alarma and tiempo <= 3:
    print("DERROTA POR BLOQUEO")

#Ejercicio 4

nombre_gladiador = input("Elija el nombre del Gladiador: ")

while not nombre_gladiador.isalpha() or nombre_gladiador == "":
    nombre_gladiador=input("Ingrese solo letras y sin espacios libres: ")
print("Nombre ingresado correctamente")

vida_gladiador = 100
vida_enemigo = 100
pociones = 3
ataque_pesado = 15
daño_enemigo = 12
turno_gladiador = True

print("Bienvenidos a la Arena!")

while vida_gladiador > 0 and vida_enemigo > 0:
    print(f"{nombre_gladiador} tu vida actual es {vida_gladiador} y tienes {pociones} pociones, la vida del enemigo es {vida_enemigo}")

    print("1) ATAQUE PESADO")
    print("2)Rafaga veloz")
    print("3) Curar")
    opcion = input("Elije una opcion! ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        opcion=input("Ingrese 1, 2 o 3: ")
    opcion_int = int(opcion)

    if opcion_int == 1:
        if vida_enemigo < 20:
            daño_critico=float(ataque_pesado * 1.5)
            vida_enemigo -= daño_critico
            print(f"Golpe Crítico de {daño_critico} de daño!")
            print("Enemigo derrotado")
        else:
            vida_enemigo -= ataque_pesado
            print(f"Ataque normal de {ataque_pesado} de daño")      
    elif opcion_int == 2:
        for i in range(3):
            vida_enemigo -= 5
            print("Golpe conectado por 5 de daño")
    elif opcion_int == 3:
        if pociones > 0 and vida_gladiador < 100:
            vida_gladiador += 30
            pociones -= 1
            print("Te curaste por 30 de vida")
        else:
            print("No tiene posciones!")
    if opcion_int == 1 or opcion_int == 2 or opcion_int == 3:
         if vida_enemigo > 0:
            vida_gladiador -= daño_enemigo
            print(f"El enemigo ataco por {daño_enemigo} de daño!")

        