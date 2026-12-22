# pip install sentence-transformers numpy
import numpy as np
from sentence_transformers import SentenceTransformer

# Reemplaza con tus 200 textos
documentos = [f"Documento de ejemplo número {i}" for i in range(200)]

# Modelo multilingüe (funciona bien en español), 384 dimensiones
modelo = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")

# Matriz (200, 384) con vectores de norma 1
embeddings = modelo.encode(
    documentos,
    batch_size=32,
    normalize_embeddings=True,
    convert_to_numpy=True,
    show_progress_bar=True,
).astype(np.float32)


def buscar(consulta, k=5):
    """Devuelve los k documentos más parecidos a la consulta."""
    q = modelo.encode([consulta], normalize_embeddings=True)[0]
    puntajes = embeddings @ q  # similitud coseno
    mejores = np.argsort(puntajes)[::-1][:k]
    return [(documentos[i], float(puntajes[i])) for i in mejores]


print(embeddings.shape, f"{embeddings.nbytes / 1024:.0f} KB")
for doc, puntaje in buscar("ejemplo número 7"):
    print(f"{puntaje:.3f}  {doc}")