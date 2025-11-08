import asyncio

async def fetch_async(name, sec=2):
    print(f"[gather] {name} 시작")
    await asyncio.sleep(sec)
    print(f"[gather] {name} 끝")
    return f"{name}-result"

async def main():
    start = asyncio.get_event_loop().time()
    r1, r2, r3 = await asyncio.gather(
        fetch_async("A"),
        fetch_async("B"),
        fetch_async("C")
    )
    print("결과:", r1, r2, r3)
    print("총 소요:", round(asyncio.get_event_loop().time() - start, 2), "초")

if __name__ == "__main__":
    asyncio.run(main())