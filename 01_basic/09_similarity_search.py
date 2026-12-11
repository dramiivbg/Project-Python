import psycopg
from psycopg.types.json import Jsonb
from pgvector.psycopg import register_vector
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")  # 384 dimensiones
conn = psycopg.connect(
    "postgresql://postgres:secret@localhost:5432/vectores", autocommit=True
)
register_vector(conn)

# Activar escaneo iterativo para que los filtros no recorten resultados
conn.execute("SET hnsw.iterative_scan = relaxed_order")
conn.execute("SET hnsw.ef_search = 100")


def insertar(contenido, categoria=None, idioma=None, anio=None,
             etiquetas=None, metadata=None):
    emb = model.encode(contenido)
    conn.execute(
        """INSERT INTO documentos2
           (contenido, categoria, idioma, anio, etiquetas, metadata, embedding)
           VALUES (%s, %s, %s, %s, %s, %s, %s)""",
        (contenido, categoria, idioma, anio, etiquetas or [],
         Jsonb(metadata or {}), emb),
    )


def buscar(texto, k=5, categoria=None, idioma=None, anio_min=None,
           anio_max=None, etiquetas_cualquiera=None, metadata=None):
    """Búsqueda por similitud con filtros opcionales."""
    emb = model.encode(texto)
    condiciones, params = [], []

    if categoria:
        condiciones.append("categoria = %s"); params.append(categoria)
    if idioma:
        condiciones.append("idioma = %s"); params.append(idioma)
    if anio_min is not None:
        condiciones.append("anio >= %s"); params.append(anio_min)
    if anio_max is not None:
        condiciones.append("anio <= %s"); params.append(anio_max)
    if etiquetas_cualquiera:
        condiciones.append("etiquetas && %s"); params.append(etiquetas_cualquiera)  # solapamiento
    if metadata:
        condiciones.append("metadata @> %s"); params.append(Jsonb(metadata))        # contiene

    where = ("WHERE " + " AND ".join(condiciones)) if condiciones else ""

    sql = f"""
        SELECT id, contenido, categoria, anio, etiquetas, metadata,
               1 - (embedding <=> %s) AS similitud
        FROM documentos2
        {where}
        ORDER BY embedding <=> %s
        LIMIT %s
    """
    # Los %s de SELECT y ORDER BY van antes/después de los del WHERE
    return conn.execute(sql, [emb, *params, emb, k]).fetchall()





insertar("Python es ideal para ciencia de datos", "tecnologia", "es", 2024,
         ["python", "datos"], {"autor": "ana", "nivel": "basico"})
insertar("Rust ofrece seguridad de memoria sin recolector", "tecnologia", "es", 2023,
         ["rust", "sistemas"], {"autor": "luis", "nivel": "avanzado"})
insertar("El Barcelona ganó el clásico anoche", "deportes", "es", 2024,
         ["futbol"], {"autor": "ana", "nivel": "basico"})
insertar("Receta de arepas colombianas", "cocina", "es", 2022,
         ["receta"], {"autor": "marta", "nivel": "basico"})

# Solo tecnología desde 2024
for r in buscar("lenguajes de programación", categoria="tecnologia", anio_min=2024):
    print(r[1], round(r[6], 3))

# Documentos de la autora ana, cualquier categoría
for r in buscar("noticias", metadata={"autor": "ana"}):
    print(r[1], round(r[6], 3))

# Con etiquetas
for r in buscar("programar", etiquetas_cualquiera=["python", "rust"]):
    print(r[1], round(r[6], 3))