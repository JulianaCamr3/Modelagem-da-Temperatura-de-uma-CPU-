import numpy as np
from scipy.integrate import odeint

def cpu_ode(T, t, k_heat, k_cool, T_env, load_func):
    """
    Define a EDO: dT/dt = k_heat * P(t) - k_cool * (T - T_env)
    """
    P = load_func(t)
    dTdt = (k_heat * P) - (k_cool * (T - T_env))
    return dTdt

def solve_system(duration, k_heat, k_cool, T_env, initial_temp, load_profile_func):
    """
    Resolve a EDO e retorna os dados prontos para plotagem.
    """
    # Resolução: 20 pontos por segundo para garantir suavidade
    steps = int(duration * 20) 
    t = np.linspace(0, duration, steps)
    
    # Resolve a equação diferencial
    temps = odeint(
        cpu_ode, 
        initial_temp, 
        t, 
        args=(k_heat, k_cool, T_env, load_profile_func)
    ).flatten()
    
    # Recalcula a carga P(t) para poder plotar o gráfico de carga também
    loads = [load_profile_func(time) for time in t]
    
    return t, temps, loads