# clasificador.py

def calcular_puntaje(imagen, pesos):
    score = 0.0
    for i in range(len(imagen)):
        score += imagen[i] * pesos[i]
    return score

def clasificar_patron(imagen, pesos, threshold):
    score = calcular_puntaje(imagen, pesos)
    
    # Regla de clasificación solicitada en la tarea
    if score > threshold:
        decision = "Es una T"
    else:
        decision = "No es una T"
        
    return score, decision