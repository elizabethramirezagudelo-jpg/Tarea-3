import streamlit as st
import datos
import clasificador

st.set_page_config(page_title="Clasificador de Patrones", layout="centered")

st.title("🧠 Máquina de Decisión: Clasificador de 'T'")
st.write("Tarea 3 — Construida manualmente en Python puro (Sin librerías de ML).")

# 1. INTERFAZ: Panel lateral para los controles (Sliders y Números)
st.sidebar.header("🎛️ Configuración de Parámetros")

# Slider para el Threshold
threshold = st.sidebar.slider("Modificar Threshold (Umbral)", min_value=-5.0, max_value=10.0, value=0.0, step=0.5)

# Controles para los 9 pesos (organizados en una cuadrícula de 3x3 en el sidebar)
st.sidebar.subheader("Pesos de los Píxeles (Matriz 3x3)")
pesos = [0.0] * 9

for fila_idx in range(3):
    cols = st.sidebar.columns(3)
    for col_idx in range(3):
        idx = fila_idx * 3 + col_idx
        pesos[idx] = cols[col_idx].number_input(f"Píxel {idx}", min_value=-2.0, max_value=2.0, value=0.0, step=0.5, key=f"w_{idx}")

# 2. EVALUACIÓN DE EJEMPLOS
st.header("📋 Evaluación del Banco de Ejemplos")
st.write("Modifica los pesos en la barra lateral para intentar clasificar correctamente estas imágenes.")

# Recorremos los ejemplos que tienes guardados en datos.py
for clave, (img, nombre) in datos.banco_ejemplos.items():
    st.subheader(f"Ejemplo {clave}: {nombre}")
    
    col_izq, col_der = st.columns(2)
    
    with col_izq:
        st.write("**Visualización del Patrón:**")
        for i in range(0, 9, 3):
            fila = img[i:i+3]
            bloques = " ".join(["⬛" if pixel == 1 else "⬜" for pixel in fila])
            st.markdown(f"#### {bloques}")
            
    with col_der:
        st.write("**Resultado del Clasificador:**")
        
        score, decision = clasificador.clasificar_patron(img, pesos, threshold)
        
        st.metric(label="Puntaje Calculado (Score)", value=f"{score:.2f}")
        
        if decision == "Es una T":
            st.success(f"🎯 Decisión: {decision}")
        else:
            st.error(f"❌ Decisión: {decision}")
            
    st.markdown("---")