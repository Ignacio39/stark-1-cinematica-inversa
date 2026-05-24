import math

# --- Funciones --- 
def pedir_y_comprobar():
    l1 = float(input("Ingrese la longitud del brazo 1: "))
    l2 = float(input("Ingrese la longitud del brazo 2: "))
    x = float(input("Ingrese la coordenada x del punto objetivo: "))
    y = float(input("Ingrese la coordenada y del punto objetivo: "))
    
    distancia = math.sqrt(x**2 + y**2)
    radio_maximo = l1 + l2
    radio_minimo = abs(l1 - l2)

    if distancia > radio_maximo:
        print("\n" + "!" * 40)
        print("       🛑 ALERTA DE ALCANCE 🛑")
        print(f"MOTIVO: El punto ({x}, {y}) está fuera del área de trabajo.")
        print(f"DISTANCIA AL OBJETIVO: {distancia:.2f}")
        print(f"ALCANCE MÁXIMO DEL BRAZO: {radio_maximo:.2f}")
        print("!" * 40)
        return False, l1, l2, x, y
    
    elif distancia < radio_minimo:
        print("\n" + "!" * 40)
        print("       🛑 ALERTA DE ALCANCE 🛑")
        print(f"MOTIVO: El punto ({x}, {y}) está demasiado cerca del origen para ser alcanzado.")
        print(f"DISTANCIA AL OBJETIVO: {distancia:.2f}")
        print(f"ALCANCE MÍNIMO DEL BRAZO: {radio_minimo:.2f}")
        print("!" * 40)
        return False, l1, l2, x, y
    
    else:
        return True, l1, l2, x, y

def cos_q2(l1, l2, x, y):
    distancia = math.sqrt(x**2 + y**2)
    return (distancia**2 - l1**2 - l2**2) / (2 * l1 * l2)

def codo(l1, l2, x, y):
    print("Ingrese (1 para Codo arriba, 2 para Codo abajo): ")
    opcion = int(input())
    valor_cos = cos_q2(l1, l2, x, y)

    if valor_cos > 1 or valor_cos < -1:
        print("\n" + "!" * 40)
        print("       🛑 ALERTA DE SEGURIDAD 🛑")
        print("   MOVIMIENTO BLOQUEADO POR EL SISTEMA")
        print("!" * 40)
        print(f"MOTIVO: El valor coseno {valor_cos} está fuera del rango [-1, 1].")
        print("ESTADO: Motores desactivados para evitar daños.")
        print("!" * 40 + "\n")
    
    else: 
        if opcion == 1:
            print("Codo arriba seleccionado.")
            sen_q2 = - math.sqrt(1 - valor_cos**2)
            q2_rad = math.atan2(sen_q2, valor_cos)
            q2_deg = math.degrees(q2_rad)

            if -95 < q2_deg < 95:
                print("El ángulo q2 esta dentro del rango 95 y -95 grados.")
                q1_rad = math.atan2(y, x) - math.atan2(l2 * sen_q2, l1 + l2 * valor_cos)
                q1_deg = math.degrees(q1_rad)

                if -120 < q1_deg < 120:
                    print("El ángulo q1 esta dentro del rango 120 y -120 grados.")
                    print("-" * 30)
                    print(f"Ángulo q1: {q1_deg:.2f} grados")
                    print(f"Ángulo q2: {q2_deg:.2f} grados")
                    print("-" * 30)
                else:
                    print("\n" + "!" * 40)
                    print("       🛑 ALERTA DE SEGURIDAD 🛑")
                    print("   MOVIMIENTO BLOQUEADO POR EL SISTEMA")
                    print("!" * 40)
                    print(f"MOTIVO: El ángulo q1 = {q1_deg:.2f} está fuera de los límites físicos.")
                    print("ESTADO: Motores desactivados para evitar daños.")
                    print("!" * 40 + "\n")

            else:
                print("\n" + "!" * 40)
                print("       🛑 ALERTA DE SEGURIDAD 🛑")
                print("   MOVIMIENTO BLOQUEADO POR EL SISTEMA")
                print("!" * 40)
                print(f"MOTIVO: El ángulo q2 = {q2_deg:.2f} está fuera de los límites físicos.")
                print("ESTADO: Motores desactivados para evitar daños.")
                print("!" * 40 + "\n")

        elif opcion == 2:
            print("Codo abajo seleccionado.")
            sen_q2 = math.sqrt(1 - valor_cos**2)
            q2_rad = math.atan2(sen_q2, valor_cos)
            q2_deg = math.degrees(q2_rad)

            if -95 < q2_deg < 95:
                print("El ángulo q2 esta dentro del rango 95 y -95 grados.")
                q1_rad = math.atan2(y, x) - math.atan2(l2 * sen_q2, l1 + l2 * valor_cos)
                q1_deg = math.degrees(q1_rad)

                if -120 < q1_deg < 120:
                    print("El ángulo q1 esta dentro del rango 120 y -120 grados.")
                    print("-" * 30)
                    print(f"Ángulo q1: {q1_deg:.2f} grados")
                    print(f"Ángulo q2: {q2_deg:.2f} grados")
                    print("-" * 30)
                else:
                    print("\n" + "!" * 40)
                    print("       🛑 ALERTA DE SEGURIDAD 🛑")
                    print("   MOVIMIENTO BLOQUEADO POR EL SISTEMA")
                    print("!" * 40)
                    print(f"MOTIVO: El ángulo q1 = {q1_deg:.2f} está fuera de los límites físicos.")
                    print("ESTADO: Motores desactivados para evitar daños.")
                    print("!" * 40 + "\n")
            else:
                print("\n" + "!" * 40)
                print("       🛑 ALERTA DE SEGURIDAD 🛑")
                print("   MOVIMIENTO BLOQUEADO POR EL SISTEMA")
                print("!" * 40)
                print(f"MOTIVO: El ángulo q2 = {q2_deg:.2f} está fuera de los límites físicos.")
                print("ESTADO: Motores desactivados para evitar daños.")
                print("!" * 40 + "\n")

        else:
            print("Opción no válida. Por favor, seleccione 1 o 2.")
            print("Saliendo del programa.")

# --- Programa principal ---
print("==========================================")
print("       🚀 MISIÓN STARK-1: ACTIVADA 🚀     ")
print("   Simulador de Cinemática para el Brazo  ")
print("==========================================")
print("\nSistemas en línea... 🔌")
print("Por favor, ingrese los parámetros de la misión")

alcanzable, l1, l2, x, y = pedir_y_comprobar()

if alcanzable:
    print("El punto objetivo es alcanzable.")
    codo(l1, l2, x, y)
