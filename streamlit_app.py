import datos
import clasificador

def dibujar_imagen(imagen):
    """Dibuja la matriz de 3x3 en la consola usando caracteres visuales."""
    for i in range(0, 9, 3):
        fila = imagen[i:i+3]
        # Cambia 1 por bloque lleno y 0 por bloque vacío
        print(" ".join(["██" if pixel == 1 else "░░" for pixel in fila]))

def ejecutar_interfaz():
    # Inicializamos los 9 pesos en 0.0 y el threshold en 0.0
    pesos = [0.0] * 9
    threshold = 0.0

    while True:
        print("\n" + "="*50)
        print("       MÁQUINA DE DECISIÓN (PERCEPTRÓN MANUAL) ")
        print("="*50)
        print(f"-> Threshold Actual: {threshold}")
        print(f"-> Pesos Actuales:   {pesos}")
        print("-"*50)
        print("1. Modificar Threshold (Umbral)")
        print("2. Modificar un Peso (Índices del 0 al 8)")
        print("3. Evaluar Banco de Ejemplos")
        print("4. Salir del programa")
        print("-"*50)
        
        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            try:
                threshold = float(input("Introduce el nuevo valor para el threshold: "))
            except ValueError:
                print("Error: Por favor introduce un número válido.")

        elif opcion == "2":
            try:
                idx = int(input("¿Qué posición de peso quieres modificar (0 al 8)?: "))
                if 0 <= idx <= 8:
                    nuevo_peso = float(input(f"Introduce el nuevo peso para la posición {idx}: "))
                    pesos[idx] = nuevo_peso
                else:
                    print("Error: El índice debe estar entre 0 y 8.")
            except ValueError:
                print("Error: Entrada inválida.")

        elif opcion == "3":
            print("\n" + "#"*20 + " EVALUANDO EJEMPLOS " + "#"*20)
            
            # Usamos los datos importados desde datos.py
            for clave, (img, nombre) in datos.banco_examples.items() if hasattr(datos, 'banco_examples') else datos.banco_ejemplos.items():
                print(f"\n[Ejemplo {clave}] - {nombre}")
                dibujar_imagen(img)
                
                # Llamamos a la lógica importada de clasificador.py
                score, decision = clasificador.clasificar_patron(img, pesos, threshold)
                
                print(f"   Puntaje calculado: {score}")
                print(f"   Threshold:         {threshold}")
                print(f"   DECISIÓN FINAL:    --> ¡{decision}! <--")
            print("#"*60)

        elif opcion == "4":
            print("\n¡Programa finalizado con éxito!")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")

if __name__ == "__main__":
    ejecutar_interfaz()