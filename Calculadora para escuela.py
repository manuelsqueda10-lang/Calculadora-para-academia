#Calculadora para una escuela

# ==========================================
# Declaración de funciones matemáticas
# ==========================================

#Calcula la potencia usando recursividad.
# #Funcion de potencia numerica
def potencia_numerica(base, exponente):
    if exponente == 0:
        return 1
    else:
        return base * potencia_numerica(base, exponente - 1)


#Calcula la suma de todos los números desde 1 hasta ese número usando recursividad.
#Funcion de suma numerica
def suma_acumulada(n):
    if n == 1:
        return 1
    else:
        return n + suma_acumulada(n - 1)
    

#Calcula su factorial usando recursividad.
#Funcion de factorial
def factorial(fac_n):
    if fac_n == 0 or fac_n == 1:
        return 1
    else:
        return fac_n * factorial(fac_n - 1)

#El sistema pide un número entero positivo y calcula la suma de todos sus dígitos usando recursividad
#Funcion de suma de digitos
def suma_digitos(num):
    if num == 1:
        return 1
    else:
        return (num % 10) + suma_digitos(num // 10)

# ==========================================
# Funciones de control del sistema
# ==========================================

def ver_reporte(historial):
    print("\n=================== REPORTE DE LA SESIÓN ===================")
    if not historial:
        print("Aún no se han realizado cálculos en esta sesión.")
        print("============================================================\n")
        return

    # Títulos alineados con las mismas posiciones de abajo
    print(f"{'No. Op':<8} | {'Tipo de cálculo':<18} | {'Datos ingresados':<22} | {'Resultado obtenido':<15}")
    print("-" * 75)
    
    c_potencia = 0
    c_sumas = 0
    c_factorial = 0  
    c_digitos = 0

    for i, calculo in enumerate(historial, start=1):
        print(f"{i:<8} | {calculo['tipo']:<18} | {calculo['datos']:<22} | {calculo['resultado']:<15}")

        if calculo['tipo'] == "potencia":
            c_potencia += 1
        elif calculo['tipo'] == "suma acumulada":
            c_sumas += 1
        elif calculo['tipo'] == "factorial":
            c_factorial += 1
        elif calculo['tipo'] == "suma de digitos":
            c_digitos += 1

    print("============================================================\n")

    # Cuadro resumen solicitado por la Extensión 2
    print(f" Potencias calculadas:          {c_potencia}")
    print(f" Sumas acumuladas calculadas:   {c_sumas}")
    print(f" Factoriales calculados:        {c_factorial}")
    print(f" Sumas de dígitos calculadas:   {c_digitos}")
    print(f" Total de operaciones:          {len(historial)}")
    print("============================================================\n")

def salir_sistema():
    print("\n====================================================")
    print(" ¡Gracias por usar el sistema de cálculo numérico!")
    print("           Saliendo del programa... ¡Adiós!")
    print("====================================================\n")
    # Termina la ejecución 
    exit()

# ==========================================
# Flujo Principal e Historial
# ==========================================

historial_calculos = []

while True:
    print("\nElija una opcion")
    print("1--Potencia numerica: ")
    print("2--Suma acumulada: ")
    print("3--Factorial: ")
    print("4--Registro de uso: ")
    print("5--Salida: ")

    opcion = input("Ingrese la opcion deseada: ")

    if opcion == "1":
        print("\n---Calculo de potencia---")
        base = int(input("Ingrese la base: "))
        #VALIDACIÓN: El exponente no puede ser negativo
        while True:
            exponente = int(input("Ingrese el exponente: "))
            if exponente >= 0:
                break
            print("Error. El exponente no puede ser negativo, intente de nuevo")

        
        res = potencia_numerica(base, exponente)
        print(f"Resultado es: {res}")

        #Guardamos en el historial
        historial_calculos.append({
            "tipo":"potencia",
            "datos":f"Base: {base}, Exponente {exponente}",
            "resultado":res
        })
        
    elif opcion == "2":
        print("\n---Calculo de suma acumulada---")

        while True:
            n = int(input("Ingrese un numero: "))
            if n > 0:
                break
            print("Error. El numero tine que ser positivo, intente de nuevo")

        res = suma_acumulada(n)
        print(f"La suma de todos los numeros {n} el resultado es {res}")

        #Guardamos en el historial
        historial_calculos.append({
            "tipo": "Suma Acumulada",
            "datos": f"n = {n}",
            "resultado": res
        })
        
    elif opcion == "3":
        print("\n---Cálculo de Factorial---")
        while True:
            fac_n = int(input("Ingrese el número para hacer cálculo: "))
            if fac_n >= 0:
                break
            print("Error. El numero tiene que ser positivo, intente de nuevo")
        
        res = factorial(fac_n)
        print(f"El factorial de {fac_n} es: {res}")
        
        #Guardamos en el historial
        historial_calculos.append({
            "tipo": "Factorial",
            "datos": f"n = {fac_n}",
            "resultado": res
        })
        
    elif opcion == "4":
        ver_reporte(historial_calculos)

    elif opcion == "5":
        salir_sistema()

    elif opcion == "6":
        print("\n---Suma de digitos---")
        while True:
            num = int(input("Ingrese un valor:"))
            if num > 0:
                break
            print("Error. El numero tiene que ser positivo, intente de nuevo")

        res = suma_digitos(num)
        print(f"El valos sumado {num} es: {res}")

        #Guardamos en el historial
        historial_calculos.append({
            "tipo": "suma de digitos",
            "datos": f"num = {num}",
            "resultados": res
        })  

    else:
        print("Opcion invalida, intente de nuevo")
