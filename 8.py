import asyncio


async def greet(name: str, delay: float) -> str:
    print(f"{name} yugurishni boshlandi")
    await asyncio.sleep(delay)
    print(f"{name} marraga yetib keldi.")
    return f"Salom, {name}!"


async def main():
    results = await asyncio.gather(
        greet("Dilshod", 2),  
        greet("Mavlon", 1), 
        greet("Rustam", 3) 
    )
    print(results)


asyncio.run(main())
