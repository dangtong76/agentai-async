import asyncio
from time import sleep

async def async_task(name):
    print(f"Task {name} started.")
    await asyncio.sleep(1)# Simulates a delay
    print(f"Task {name} finished.")

async def main():
    await asyncio.gather(async_task("A"), async_task("B"))
    
asyncio.run(main())