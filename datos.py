# datos.py

# Representación visual de los ejemplos (1 = Pintado, 0 = Vacío)
# [1, 1, 1]  <- Techo
# [0, 1, 0]  <- Tronco
# [0, 1, 0]  <- Tronco
t_perfecta = [1, 1, 1, 
              0, 1, 0, 
              0, 1, 0]

# Una T que está un píxel movida hacia la izquierda
t_desplazada = [1, 1, 0, 
                1, 0, 0, 
                1, 0, 0]

# Una forma de "H" (No es una T)
forma_h = [1, 0, 1, 
           1, 1, 1, 
           1, 0, 1]

# Una línea horizontal (No es una T)
linea_horizontal = [1, 1, 1, 
                    0, 0, 0, 
                    0, 0, 0]

# Diccionario
banco_ejemplos = {
    "1": (t_perfecta, "T Perfecta (Ejemplo Positivo)"),
    "2": (t_desplazada, "T Desplazada a la izquierda (Caso Difícil)"),
    "3": (forma_h, "Forma de H (Ejemplo Negativo)"),
    "4": (linea_horizontal, "Solo Línea Superior (Ejemplo Negativo)")
}