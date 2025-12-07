import streamlit as st
import matplotlib.pyplot as plt
import time
import numpy as np

# Importando do nosso pacote
from src.physics import solve_system
from src.profiles import get_load_profile

st.set_page_config(page_title="CPU Thermal Dynamics", layout="wide")

st.title("⚡ Simulação Dinâmica de Temperatura da CPU")

# --- Coluna Lateral: Controles ---
with st.sidebar:
    st.header("Configuração Física")
    k_heat = st.slider("k_heat (Aquecimento)", 1.0, 50.0, 25.0)
    k_cool = st.slider("k_cool (Refrigeração)", 0.01, 1.0, 0.2)
    T_env = st.number_input("Temp. Ambiente (°C)", value=25.0)
    T_init = st.number_input("Temp. Inicial (°C)", value=30.0)
    
    st.header("Cenário")
    profile = st.selectbox("Perfil de Uso da CPU", ["Step (Degrau)", "Pulses (Pulsos)", "Random (Uso Real)"])
    duration = st.slider("Duração (s)", 20, 100, 50)
    
    speed = st.radio("Velocidade da Animação", ["Normal", "Rápida (2x)", "Instantânea"])

# --- Lógica Principal ---
start_btn = st.button("▶️ Iniciar Simulação")

if start_btn:
    # 1. Preparar os dados (Backend)
    load_func = get_load_profile(profile)
    times, temps, loads = solve_system(duration, k_heat, k_cool, T_env, T_init, load_func)
    
    # 2. Configurar o "Palco" da Animação
    placeholder = st.empty() # Cria um container vazio que será atualizado
    
    # Definindo limites fixos para o gráfico não ficar "pulando"
    y_min, y_max = min(T_env, 20), max(max(temps) * 1.1, 80)
    
    # Lógica de Frames para Animação
    step_size = 5 if speed == "Rápida (2x)" else 2
    if speed == "Instantânea": step_size = len(times) # Pula direto pro fim

    # 3. Loop de Animação
    for i in range(2, len(times), step_size):
        # Cria a figura (Matplotlib)
        fig, ax1 = plt.subplots(figsize=(10, 4))
        
        # --- Eixo da Temperatura (Vermelho) ---
        ax1.set_xlim(0, duration)
        ax1.set_ylim(y_min, y_max)
        ax1.set_xlabel("Tempo (s)")
        ax1.set_ylabel("Temperatura (°C)", color="tab:red")
        
        # Plota apenas até o índice 'i' (efeito de tempo passando)
        ax1.plot(times[:i], temps[:i], color="tab:red", lw=2)
        
        # Bolinha na ponta da linha (mostra valor atual)
        ax1.plot(times[i-1], temps[i-1], 'o', color="tab:red")
        
        # Linha pontilhada da temperatura ambiente
        ax1.axhline(y=T_env, color='gray', linestyle=':', alpha=0.5)

        # --- Eixo da Carga (Azul - Área preenchida) ---
        ax2 = ax1.twinx()
        ax2.set_ylim(0, 1.1)
        ax2.set_ylabel("Carga CPU (0-1)", color="tab:blue")
        ax2.fill_between(times[:i], loads[:i], color="tab:blue", alpha=0.1)
        ax2.plot(times[:i], loads[:i], color="tab:blue", lw=1, alpha=0.3)

        # Atualiza o título dinamicamente
        plt.title(f"Tempo: {times[i-1]:.1f}s | Temp Atual: {temps[i-1]:.1f}°C")
        plt.tight_layout()
        
        # Joga o gráfico dentro do container do Streamlit
        placeholder.pyplot(fig)
        
        # Fecha a figura para não consumir memória RAM
        plt.close(fig)
        
        # Pequena pausa para o olho humano acompanhar (exceto se for instantâneo)
        if speed != "Instantânea":
            time.sleep(0.01)

    st.success(f"Simulação finalizada! Pico de temperatura: {max(temps):.2f}°C")