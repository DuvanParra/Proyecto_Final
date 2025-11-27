import math
import os
from datetime import datetime

historial = []
mensaje_volver = "\nPresiona ENTER para continuar o 'b' para volver: "

def limpiar():
    os.system("cls" if os.name == "nt" else "clear")

def pausa():
    input(mensaje_volver)

def formato_miles(n, decimales=2):
    try:
        s = f"{n:,.{decimales}f}"
        s = s.replace(",", "X").replace(".", ",").replace("X", ".")
        return s
    except Exception:
        return str(n)

# ==========================================
# CALCULADORA CIENTÍFICA
# ==========================================
def mostrar_ayuda():
    print("Operaciones básicas: +, -, *, /, ** (potencia)")
    print("Funciones disponibles:")
    print("  sqrt(x)  -> raíz cuadrada")
    print("  sin(x), cos(x), tan(x)  -> en grados")
    print("  log(x)   -> logaritmo natural")
    print("  log10(x) -> logaritmo base 10")
    print("  fact(x)  -> factorial (entero >= 0)")

def grados_a_radianes(x):
    return x * math.pi / 180

def fact(n):
    if n < 0:
        return "Error"
    return math.factorial(int(n))

def calculadora():
    while True:
        limpiar()
        print("=== Calculadora científica ===")
        mostrar_ayuda()
        print("\nEscribe la operación o 'b' para volver al menú principal.")
        expresion = input("Operación: ").strip()
        if expresion.lower() == "b":
            return
        if expresion == "":
            print("No ingresaste nada.")
            pausa()
            continue

        funciones = {
            "sqrt": math.sqrt,
            "sin": lambda x: math.sin(grados_a_radianes(x)),
            "cos": lambda x: math.cos(grados_a_radianes(x)),
            "tan": lambda x: math.tan(grados_a_radianes(x)),
            "log": math.log,
            "log10": math.log10,
            "fact": fact,
            "pi": math.pi,
            "e": math.e
        }

        try:
            resultado = eval(expresion, {}, funciones)
            if isinstance(resultado, float):
                resultado = round(resultado, 2)
            elif isinstance(resultado, int) and resultado >= 10000:
                resultado = f"{resultado:,}".replace(",", ".")
            print("Resultado:", resultado)
            historial.append(f"Calc -> {expresion} = {resultado}")
        except Exception as error:
            print("Error al calcular:", error)

        opcion = input(mensaje_volver).strip().lower()
        if opcion == "b":
            return

# ==========================================
# CONVERSOR DE DIVISAS
# ==========================================
tasas = {
    "USD": 1.0,
    "EUR": 0.92,
    "COP": 4200,
    "MXN": 17
}

def conversor_divisas():
    while True:
        limpiar()
        print("=== Conversor de Divisas ===")
        print("Monedas disponibles:", ", ".join(tasas.keys()))
        print("Escribe 'b' en cualquier momento para volver al menú principal.")

        origen = input("Moneda origen: ").strip().upper()
        if origen.lower() == 'b': return

        destino = input("Moneda destino: ").strip().upper()
        if destino.lower() == 'b': return

        if origen not in tasas or destino not in tasas:
            print("Moneda inválida.")
            if input(mensaje_volver).strip().lower() == 'b': return
            continue

        cantidad_input = input("Cantidad: ").strip()
        if cantidad_input.lower() == 'b': return
        try:
            cantidad = float(cantidad_input)
        except:
            print("Valor inválido.")
            if input(mensaje_volver).strip().lower() == 'b': return
            continue

        en_usd = cantidad / tasas[origen]
        convertido = en_usd * tasas[destino]
        print(f"{formato_miles(cantidad)} {origen} = {formato_miles(convertido)} {destino}")
        historial.append(f"Divisa -> {formato_miles(cantidad)} {origen} = {formato_miles(convertido)} {destino}")

        if input(mensaje_volver).strip().lower() == 'b': return

# ==========================================
# CONVERSOR DE UNIDADES
# ==========================================
masa_volumen_unidades = {
    "miligramos": 0.001,
    "gramos": 1,
    "kilogramos": 1000,
    "libras": 453.59237,
    "onzas": 28.3495,
    "toneladas": 1_000_000,
    "mililitros": 1,
    "litros": 1000
}

longitud_unidades = {
    "milimetros": 0.001,
    "centimetros": 0.01,
    "metros": 1,
    "kilometros": 1000,
    "pulgadas": 0.0254,
    "pies": 0.3048,
    "yardas": 0.9144,
    "millas": 1609.34
}

tiempo_unidades = {
    "segundos":1,
    "minutos":60,
    "horas":3600,
    "dias":86400,
    "semanas":604800,
    "años":31536000
}

velocidad_unidades = {
    "metros por segundo":1,
    "kilometros por hora":1/3.6,
    "millas por hora":0.44704,
    "pies por segundo":0.3048,
    "nudos":0.514444
}

def conversor_masa_volumen():
    while True:
        limpiar()
        print("=== Conversor de Masa / Volumen / Cantidad ===")
        print("Unidades:", ", ".join(masa_volumen_unidades.keys()))
        print("Escribe 'b' en cualquier momento para volver al menú principal.")

        origen = input("Unidad origen: ").strip().lower()
        if origen == 'b': return
        destino = input("Unidad destino: ").strip().lower()
        if destino == 'b': return

        if origen not in masa_volumen_unidades or destino not in masa_volumen_unidades:
            print("Unidad inválida.")
            if input(mensaje_volver).strip().lower() == 'b': return
            continue

        valor_input = input("Valor: ").strip()
        if valor_input.lower() == 'b': return
        try:
            valor = float(valor_input)
        except:
            print("Valor inválido.")
            if input(mensaje_volver).strip().lower() == 'b': return
            continue

        if origen in ["mililitros","litros"] or destino in ["mililitros","litros"]:
            densidad_input = input("Densidad (g/ml, agua=1): ").strip()
            if densidad_input.lower() == 'b': return
            try:
                densidad = float(densidad_input)
            except:
                densidad = 1
        else:
            densidad = 1

        valor_gramos = valor * masa_volumen_unidades[origen]
        if origen in ["mililitros","litros"]:
            valor_gramos *= densidad

        resultado = valor_gramos / masa_volumen_unidades[destino]
        if destino in ["mililitros","litros"]:
            resultado /= densidad

        resultado = round(resultado,2)
        print(f"{valor} {origen} = {resultado} {destino}")
        historial.append(f"Masa/Volumen -> {valor} {origen} = {resultado} {destino}")

        if input(mensaje_volver).strip().lower() == 'b': return

def conversor_universal(diccionario, nombre_categoria):
    while True:
        limpiar()
        print(f"=== Conversor de {nombre_categoria} ===")
        print("Unidades:", ", ".join(diccionario.keys()))
        print("Escribe 'b' en cualquier momento para volver al menú principal.")

        origen = input("Unidad origen: ").strip().lower()
        if origen == 'b': return
        destino = input("Unidad destino: ").strip().lower()
        if destino == 'b': return

        if origen not in diccionario or destino not in diccionario:
            print("Unidad inválida.")
            if input(mensaje_volver).strip().lower() == 'b': return
            continue

        valor_input = input("Valor: ").strip()
        if valor_input.lower() == 'b': return
        try:
            valor = float(valor_input)
        except:
            print("Valor inválido.")
            if input(mensaje_volver).strip().lower() == 'b': return
            continue

        resultado = valor * diccionario[origen] / diccionario[destino]
        resultado = round(resultado,2)
        print(f"{valor} {origen} = {resultado} {destino}")
        historial.append(f"{nombre_categoria} -> {valor} {origen} = {resultado} {destino}")

        if input(mensaje_volver).strip().lower() == 'b': return

def conversor_temperatura():
    while True:
        limpiar()
        print("=== Conversor de Temperatura ===")
        print("Unidades: C, F, K")
        print("Escribe 'b' en cualquier momento para volver al menú principal.")
        origen = input("Unidad origen: ").strip().upper()
        if origen == 'B': return
        destino = input("Unidad destino: ").strip().upper()
        if destino == 'B': return
        valor_input = input("Valor: ").strip()
        if valor_input.lower() == 'b': return
        try:
            valor = float(valor_input)
        except:
            print("Valor inválido.")
            if input(mensaje_volver).strip().lower() == 'b': return
            continue

        if origen == "C": c = valor
        elif origen == "F": c = (valor - 32) * 5/9
        elif origen == "K": c = valor - 273.15
        else:
            print("Unidad inválida.")
            if input(mensaje_volver).strip().lower() == 'b': return
            continue

        if destino == "C": resultado = c
        elif destino == "F": resultado = c * 9/5 + 32
        elif destino == "K": resultado = c + 273.15
        else:
            print("Unidad inválida.")
            if input(mensaje_volver).strip().lower() == 'b': return
            continue

        resultado = round(resultado,2)
        print(f"{valor} {origen} = {resultado} {destino}")
        historial.append(f"Temperatura -> {valor} {origen} = {resultado} {destino}")

        if input(mensaje_volver).strip().lower() == 'b': return

def calcular_imc():
    while True:
        limpiar()
        print("=== Calculadora de IMC ===")
        print("Escribe 'b' en cualquier momento para volver al menú principal.")
        peso_input = input("Peso (kg): ").strip()
        if peso_input.lower() == 'b': return
        altura_input = input("Altura (m): ").strip()
        if altura_input.lower() == 'b': return
        try:
            peso = float(peso_input)
            altura = float(altura_input)
            imc = round(peso / (altura ** 2),2)
            print("Tu IMC es:", imc)
            historial.append(f"IMC -> peso={peso}, altura={altura}, IMC={imc}")
        except:
            print("Valor inválido.")
        if input(mensaje_volver).strip().lower() == 'b': return

def calcular_fecha():
    while True:
        limpiar()
        print("=== Diferencia entre fechas ===")
        print("Formato: dd/mm/aaaa")
        print("Escribe 'b' en cualquier momento para volver al menú principal.")
        
        f1 = input("Fecha 1: ").strip()
        if f1.lower() == 'b': return
        f2 = input("Fecha 2: ").strip()
        if f2.lower() == 'b': return
        
        try:
            fecha1 = datetime.strptime(f1, "%d/%m/%Y")
            fecha2 = datetime.strptime(f2, "%d/%m/%Y")
            if fecha1 > fecha2:
                fecha1, fecha2 = fecha2, fecha1

            dias_totales = (fecha2 - fecha1).days

            anio_inicio = fecha1.year
            anio_fin = fecha2.year
            bisiestos = 0
            for a in range(anio_inicio, anio_fin + 1):
                if (a % 4 == 0 and a % 100 != 0) or (a % 400 == 0):
                    bisiestos += 1

            años = dias_totales // 365
            dias_restantes = dias_totales % 365
            meses = dias_restantes // 30
            dias = dias_restantes % 30

            print(f"\nHan pasado {años} años, {meses} meses y {dias} días")
            print(f"Total de días entre fechas: {dias_totales} días")
            print(f"De esos días, aproximadamente {bisiestos} corresponden a años bisiestos")
            historial.append(f"Fecha -> {f1} hasta {f2} = {años} años, {meses} meses, {dias} días (bisiestos: {bisiestos})")

        except Exception as e:
            print("Formato inválido o error:", e)

        opcion = input(mensaje_volver).strip().lower()
        if opcion == 'b':
            return

def conversor_unidades():
    while True:
        limpiar()
        print("=== Conversor de Unidades ===")
        print("1) Masa / Volumen / Cantidad")
        print("2) Longitud")
        print("3) Tiempo")
        print("4) Velocidad")
        print("5) Temperatura")
        print("6) IMC")
        print("7) Fecha")
        print("b) Volver al menú principal")
        opcion = input("Elige una opción: ").strip().lower()
        if opcion == 'b': return

        if opcion == "1":
            conversor_masa_volumen()
        elif opcion == "2":
            conversor_universal(longitud_unidades,"Longitud")
        elif opcion == "3":
            conversor_universal(tiempo_unidades,"Tiempo")
        elif opcion == "4":
            conversor_universal(velocidad_unidades,"Velocidad")
        elif opcion == "5":
            conversor_temperatura()
        elif opcion == "6":
            calcular_imc()
        elif opcion == "7":
            calcular_fecha()
        else:
            print("Opción inválida.")
            input(mensaje_volver)

# ==========================================
# HISTORIAL
# ==========================================
def mostrar_historial():
    limpiar()
    print("=== HISTORIAL ===")
    if len(historial) == 0:
        print("No hay operaciones aún.")
    else:
        for h in historial:
            print(h)
    pausa()

# ==========================================
# MENÚ PRINCIPAL
# ==========================================
def menu():
    while True:
        limpiar()
        print("=== PROYECTO FINAL PYTHON ===")
        print("1) Calculadora científica")
        print("2) Conversor de divisas")
        print("3) Conversor de unidades")
        print("4) Ver historial")
        print("0) Salir")

        op = input("Elige una opción: ").strip()

        if op == "1":
            calculadora()
        elif op == "2":
            conversor_divisas()
        elif op == "3":
            conversor_unidades()
        elif op == "4":
            mostrar_historial()
        elif op == "0":
            print("Adiós!")
            break
        else:
            print("Opción inválida")
            input(mensaje_volver)

menu()