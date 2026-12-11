import psycopg
from pgvector.psycopg import register_vector
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
conn = psycopg.connect("postgresql://postgres:secret@localhost:5432/vectores", autocommit=True)
register_vector(conn)

# Guardar 
textos = ["El gato duerme", "Me gusta el fútbol", "Python es un lenguaje"]
for t, emb in zip(textos, model.encode(textos)):
    conn.execute("INSERT INTO documentos (contenido, embedding) VALUES (%s, %s)", (t, emb))

# Buscar los 2 más parecidos
q = model.encode("animales domésticos")
rows = conn.execute(
    "SELECT contenido, embedding <=> %s AS distancia FROM documentos ORDER BY distancia LIMIT 2",
    (q,),
).fetchall()
print(rows)