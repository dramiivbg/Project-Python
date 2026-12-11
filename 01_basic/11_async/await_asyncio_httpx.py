
# Concurrencia y paralelismo en Python , pero espera a imprimir el resultado si todas ya se ejecutaron

import asyncio
import httpx

# URLS = [f"https://jsonplaceholder.typicode.com/posts/{i}" for i in range(1, 51)]
# URLS.append("https://jsonplaceholder.typicode.com/endpoint-inexistente")  # provoca 404

# async def obtener(client: httpx.AsyncClient, url: str, sem: asyncio.Semaphore) -> dict:
#     async with sem:  # limita a N peticiones simultáneas
#         try:
#             r = await client.get(url)
#             r.raise_for_status()
#             return {"url": url, "ok": True, "data": r.json()}
#         except httpx.HTTPStatusError as e:
#             return {"url": url, "ok": False, "error": f"HTTP {e.response.status_code}"}
#         except httpx.RequestError as e:
#             return {"url": url, "ok": False, "error": f"Red: {type(e).__name__}"}

# async def main():
#     sem = asyncio.Semaphore(10)  # máximo 10 a la vez
#     timeout = httpx.Timeout(10.0, connect=5.0)

#     async with httpx.AsyncClient(timeout=timeout) as client:
#         resultados = await asyncio.gather(*(obtener(client, u, sem) for u in URLS))

#     exitosos = [r for r in resultados if r["ok"]]
#     fallidos = [r for r in resultados if not r["ok"]]
#     print(f"Exitosos: {len(exitosos)} | Fallidos: {len(fallidos)}")
#     for f in fallidos:
#         print(f"  ✗ {f['url']} -> {f['error']}")


# Concurrencia y paralelismo en Python , no espera a que todas terminen para imprimir el resultado, sino que imprime apenas esté disponible

async def obtener(client, i):
    r = await client.get(f"https://jsonplaceholder.typicode.com/posts/{i}")
    return i, r.json()["title"]

async def main():
    async with httpx.AsyncClient() as client:
        tareas = [asyncio.create_task(obtener(client, i)) for i in range(1, 6)]

        # Procesa cada resultado apenas esté disponible
        for futura in asyncio.as_completed(tareas):
            i, titulo = await futura
            print(f"Post {i}: {titulo[:40]}...")

asyncio.run(main())


