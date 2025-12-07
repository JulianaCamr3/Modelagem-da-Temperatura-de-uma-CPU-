import numpy as np

def get_load_profile(profile_name):
    """Retorna uma função P(t) baseada na escolha do usuário."""
    
    if profile_name == "Step (Degrau)":
        # Carga sobe para 100% entre 10s e 40s
        def load(t):
            return 1.0 if 10 <= t <= 40 else 0.1
        return load

    elif profile_name == "Pulses (Pulsos)":
        # Carga oscila periodicamente (ex: compilando arquivos pequenos)
        def load(t):
            return 0.8 if (int(t) % 5) < 2 else 0.2
        return load
        
    elif profile_name == "Random (Uso Real)":
        # Simula flutuação aleatória suave
        def load(t):
            val = 0.5 + 0.4 * np.sin(t/3) + 0.1 * np.sin(t)
            return np.clip(val, 0.1, 1.0) # Mantém entre 10% e 100%
        return load
    
    else:
        # Padrão: Constante 50%
        return lambda t: 0.5