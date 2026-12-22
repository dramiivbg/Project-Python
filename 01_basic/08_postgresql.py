# import psycopg
# from pgvector.psycopg import register_vector
# from sentence_transformers import SentenceTransformer

# model = SentenceTransformer("all-MiniLM-L6-v2")
# conn = psycopg.connect("postgresql://postgres:secret@localhost:5432/vectores", autocommit=True)
# register_vector(conn)

# # Guardar 
# textos = ["El gato duerme", "Me gusta el fútbol", "Python es un lenguaje"]
# for t, emb in zip(textos, model.encode(textos)):
#     conn.execute("INSERT INTO documentos (contenido, embedding) VALUES (%s, %s)", (t, emb))

# # Buscar los 2 más parecidos
# q = model.encode("animales domésticos")
# rows = conn.execute(
#     "SELECT contenido, embedding <=> %s AS distancia FROM documentos ORDER BY distancia LIMIT 2",
#     (q,),
# ).fetchall()
# print(rows)


import psycopg
from pgvector.psycopg import register_vector
from sentence_transformers import SentenceTransformer

# Modelo gratuito, local, funciona en español (384 dimensiones)
modelo = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

with psycopg.connect("postgresql://postgres:secret@localhost:5432/vectores") as conn:
    conn.execute("CREATE EXTENSION IF NOT EXISTS vector")
    register_vector(conn)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS documentos3 (
            id bigserial PRIMARY KEY,
            texto text NOT NULL,
            embedding vector(384)
        )
    """)

    # Guardar
    for texto in ["El gato duerme en el sofá", "La bolsa subió hoy", "Mi perro juega en el parque"]:
        conn.execute(
            "INSERT INTO documentos3 (texto, embedding) VALUES (%s, %s)",
            (texto, modelo.encode(texto)),
        )

    # Buscar los más parecidos (<=> es distancia coseno)
    consulta = modelo.encode("mascotas")
    filas = conn.execute(
        "SELECT texto, 1 - (embedding <=> %s) AS similitud "
        "FROM documentos3 ORDER BY embedding <=> %s LIMIT 2",
        (consulta, consulta),
    ).fetchall()
    print(filas)