# import asyncio
# import os

# import aiohttp


# async def main():
#     # Number of concurrent workers (coroutines) to run in parallel
#     # Each worker will make requests independently
#     concurrency = 10

#     async def sending_coroutine(t: int, session: aiohttp.ClientSession) -> None:
#         """
#         Worker coroutine that makes multiple sequential API requests.

#         Args:
#             t: Worker ID number for tracking/debugging
#             session: Shared aiohttp session for connection pooling

#         Each worker makes 100 requests sequentially, sharing the same
#         session across all requests to reuse TCP connections.
#         """
#         # Each worker makes 100 requests
#         for i in range(100):
#             # Use async context manager to ensure response is properly closed
#             async with session.post(
#                 # Update for your endpoint, model, and input data
#                 # "a " * 1000 creates a ~1000-token string to test larger payloads
#                 f"https://api.voyageai.com/v1/embeddings",
#                 headers={"Authorization": f"Bearer {os.getenv('VOYAGE_API_KEY')}"},
#                 json={"model": "voyage-4-large", "input": ["a " * 1000]}
#             ) as response:
#                 assert response.status == 200, (
#                     f"Response status code {response.status}: {response.text}"
#                 )
#                 # Log progress showing which worker and which iteration
#                 print(f"Processed request {i=} in thread {t=}")

#     # Create a single session to be shared across all workers
#     # This enables connection pooling and reduces overhead
#     async with aiohttp.ClientSession() as session:
#         # asyncio.gather runs all coroutines concurrently
#         # The * operator unpacks the list comprehension into separate arguments
#         # Creates 10 workers (t=0 through t=9), each sharing the same session
#         await asyncio.gather(
#             *[sending_coroutine(t, session) for t in range(concurrency)],
#         )


# if __name__ == "__main__":
#     # Entry point: starts the async event loop and runs main()
#     # asyncio.run() handles event loop creation, execution, and cleanup
#     asyncio.run(main())


# import asyncio, os
# import aiohttp

# async def main():
#     textos = ["Cómo cambiar mi contraseña", "Receta de sancocho", "Olvidé mi clave"]
#     headers = {"Authorization": f"Bearer {os.getenv('VOYAGE_API_KEY')}"}
#     cuerpo = {"model": "voyage-4-large", "input": textos}

#     async with aiohttp.ClientSession() as session:
#         for intento in range(5):
#             async with session.post("https://api.voyageai.com/v1/embeddings",
#                                     headers=headers, json=cuerpo) as r:
#                 if r.status == 429:
#                     print("Límite alcanzado, esperando...")
#                     await asyncio.sleep(25 * (intento + 1))
#                     continue
#                 if r.status != 200:
#                     raise RuntimeError(f"{r.status}: {await r.text()}")
#                 datos = await r.json()
#                 print([len(d["embedding"]) for d in datos["data"]])
#                 return
#         print("No se pudo después de 5 intentos")

# asyncio.run(main())


documents = [
    "The Mediterranean diet emphasizes fish, olive oil, and vegetables, believed to reduce chronic diseases.",
    "Photosynthesis in plants converts light energy into glucose and produces essential oxygen.",
    "20th-century innovations, from radios to smartphones, centered on electronic advancements.",
    "Rivers provide water, irrigation, and habitat for aquatic species, vital for ecosystems.",
    "Apple’s conference call to discuss fourth fiscal quarter results and business updates is scheduled for Thursday, November 2, 2023 at 2:00 p.m. PT / 5:00 p.m. ET.",
    "Shakespeare's works, like 'Hamlet' and 'A Midsummer Night's Dream,' endure in literature."
]

import voyageai

vo = voyageai.Client()
# # This will automatically use the environment variable VOYAGE_API_KEY.
# # Alternatively, you can use vo = voyageai.Client(api_key="<your secret key>")

# # Embed the documents
# documents_embeddings = vo.embed(
#     documents, model="voyage-4-large", input_type="document"
# ).embeddings

# print(documents_embeddings)


# # This will automatically use the environment variable VOYAGE_API_KEY.
# # Alternatively, you can use vo = voyageai.Client(api_key="<your secret key>")

# # Embed more than 128 documents with a for loop
# batch_size = 128
# documents_embeddings = [
#     vo.embed(
#         documents[i : i + batch_size],
#         model="voyage-4-large",
#         input_type="document",
#     ).embeddings
#     for i in range(0, len(documents), batch_size)
# ]

# print(documents_embeddings)

# Print the tokenized results
tokenized = vo.tokenize(documents)
for i in range(len(documents)):
    print(tokenized[i].tokens)

# Count the total tokens
#print(vo.count_tokens(documents))


# vecinos mas cercanos

from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def k_nearest_neighbors(query_embedding, documents_embeddings, k=5):
    # Convert to numpy array
    query_embedding = np.array(query_embedding)
    documents_embeddings = np.array(documents_embeddings)

    # Reshape the query vector embedding to a matrix of shape (1, n) to make it
    # compatible with cosine_similarity
    query_embedding = query_embedding.reshape(1, -1)

    # Calculate the similarity for each item in data
    cosine_sim = cosine_similarity(query_embedding, documents_embeddings)

    # Sort the data by similarity in descending order and take the top k items
    sorted_indices = np.argsort(cosine_sim[0])[::-1]

    # Take the top k related embeddings
    top_k_related_indices = sorted_indices[:k]
    top_k_related_embeddings = documents_embeddings[sorted_indices[:k]]
    top_k_related_embeddings = [
        list(row[:]) for row in top_k_related_embeddings
    ]  # convert to list

    return top_k_related_embeddings, top_k_related_indices

query = "When is Apple's conference call scheduled?"
query_embedding = vo.embed([query], model="voyage-4-large", input_type="query").embeddings[0]
documents_embeddings = vo.embed(
     documents, model="voyage-4-large", input_type="document"
 ).embeddings
#print(k_nearest_neighbors(query_embedding, documents_embeddings));
documents_reranked = vo.rerank(query, documents, model="rerank-2.5", top_k=3)
for r in documents_reranked.results:
    print(f"Document: {r.document}")
    print(f"Relevance Score: {r.relevance_score}")
    print(f"Index: {r.index}")
    print()

# import anthropic

# # Initialize Anthropic API
# client = anthropic.Anthropic(api_key="YOUR ANTHROPIC API KEY")

retrieved_doc = documents_reranked.results

# # Take the retrieved document and use it as a prompt for the text generation model
prompt = f"Based on the information: '{retrieved_doc}', generate a response of {query}"

# message = client.messages.create(
#     model="claude-sonnet-4-5-20250929",
#     max_tokens=1024,
#     messages=[
#         {"role": "user", "content": prompt}
#     ]
# )

# print(message.content[0].text)

# from openai import OpenAI

# # Initialize OpenAI client
# client = OpenAI(api_key="YOUR OPENAI API KEY")

# response = client.chat.completions.create(
#     model="gpt-4o",
#     messages=[
#         {"role": "system", "content": "You are a helpful assistant."},
#         {"role": "user", "content": prompt},
#     ],
# )

# print(response.choices[0].message.content)

