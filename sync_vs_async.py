
import random
import time

import requests


url = "https://pokeapi.co/api/v2"
count = 1000
req = 100

def encounter():
    _id = random.randint(1, count)
    resp = requests.get(f"{url}/pokemon/{_id}")
    pokemon = resp.json()["name"].title()
    print(f"found pokemon {pokemon}")

def encounter_multiple(n):
    for _ in range(n):
        encounter()

import asyncio
import httpx
client = httpx.AsyncClient()

async def async_encounter():
    _id = random.randint(1, count)
    resp = await client.get(f"{url}/pokemon/{_id}")
    pokemon = resp.json()["name"].title()
    print(f"found pokemon {pokemon}")

async def async_encounter_multiple(n):
    tasks = [async_encounter() for _ in range(n)]
    await asyncio.gather(*tasks)


if __name__ == "__main__":
    t = time.time()
    encounter_multiple(req)
    t2 = time.time()

    at = time.time()
    asyncio.run(async_encounter_multiple(req))
    at2 = time.time()
    print(f'sync time taken {t2-t}')
    print(f'async time taken {at2-at}')

    