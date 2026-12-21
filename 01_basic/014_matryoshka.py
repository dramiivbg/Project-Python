# En un embedding tradicional, la información semántica está repartida de forma desordenada por todo el vector; si le cortas la mitad, lo arruinas.
# Con Matryoshka, durante el entrenamiento se obliga al modelo a optimizar no solo el vector completo, sino también varios prefijos (sub-vectores recortados desde el inicio) al mismo tiempo. Esto fuerza a la red neuronal a "empaquetar" lo esencial al principio:
# • Primeras dimensiones (ej. 1 a 128): tema general, idioma, intención básica.
# • Dimensiones intermedias (ej. 129 a 512): subtemas, contexto específico, entidades.
# • Últimas dimensiones (ej. 513 a 3072): matices muy sutiles, estilo o detalles técnicos profundos.

import numpy as np


def recorte_matryoshka(vector: np.ndarray, dim_objetivo: int) -> np.ndarray:
    """Recorta un embedding Matryoshka a la dimensión deseada

    y lo vuelve a normalizar (norma L2 = 1).
    """
    if dim_objetivo > len(vector):
        raise ValueError(
            f"La dimensión objetivo ({dim_objetivo}) supera el tamaño del"
            f" vector ({len(vector)})."
        )

    # 1. Recorte (slicing) de las primeras N dimensiones
    vector_recortado = vector[:dim_objetivo]

    # 2. Re-normalización L2 (fundamental tras el recorte)
    norma = np.linalg.norm(vector_recortado)
    if norma == 0:
        return vector_recortado

    return vector_recortado / norma


# --- Ejemplo de uso ---
# Simulamos un embedding original de 1536 dimensiones (ej. text-embedding-3-small)
rng = np.random.default_rng(seed=42)
emb_a = rng.standard_normal(1536)
emb_a = emb_a / np.linalg.norm(emb_a)  # Normalizado originalmente

# Simulamos un segundo embedding similar al primero
emb_b = emb_a + rng.normal(0, 0.1, 1536)
emb_b = emb_b / np.linalg.norm(emb_b)

# Recortamos ambos vectores a 256 dimensiones
emb_a_256 = recorte_matryoshka(emb_a, dim_objetivo=256)
emb_b_256 = recorte_matryoshka(emb_b, dim_objetivo=256)

# Verificamos las normas y comparamos similitud (producto punto = coseno en vectores normalizados)
print(f"Norma original: {np.linalg.norm(emb_a):.4f}")
print(
    "Norma tras recortar SIN re-normalizar:"
    f" {np.linalg.norm(emb_a[:256]):.4f}"
)
print(f"Norma tras recortar Y re-normalizar: {np.linalg.norm(emb_a_256):.4f}")

sim_original = np.dot(emb_a, emb_b)
sim_recortada = np.dot(emb_a_256, emb_b_256)

print(f"\nSimilitud original (1536d): {sim_original:.4f}")
print(f"Similitud recortada (256d): {sim_recortada:.4f}")