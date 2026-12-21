from sentence_transformers import SentenceTransformer, util

modelo = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')


frases = ["El perro corre en el parque",
          "Un can juega en el jardín",
          "La bolsa de valores cayó hoy"]

vectores = modelo.encode(frases)
print(vectores.shape)  # (número de frases, dimensiones)
print(util.cos_sim(vectores, vectores))  # Similaridad entre cada frase del vector

# from sentence_transformers import SentenceTransformer

# model = SentenceTransformer("Qwen/Qwen3-Embedding-0.6B")

# query = "Which planet is known as the Red Planet?"
# documents = [
#     "Jupiter is the largest planet in our solar system.",
#     "Mars gets its reddish color from iron minerals in its soil.",
#     "Photosynthesis lets plants turn sunlight into energy.",
# ]

# query_embedding = model.encode_query(query)
# document_embeddings = model.encode_document(documents)
# print(query_embedding.shape, document_embeddings.shape)
# # (1024,) (3, 1024)

# scores = model.similarity(query_embedding, document_embeddings)[0]
# for index in scores.argsort(descending=True):
#     print(f"{scores[index]:.4f}: {documents[index]}")