import asyncio


async def greet():
    print('before')
    await asyncio.sleep(1)
    print('after')


if __name__ == "__main__":
    asyncio.run(greet())