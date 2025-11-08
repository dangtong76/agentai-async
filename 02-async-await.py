import asyncio

async def fetch_async(name, sec=2):
    print(f"[async] {name} 시작")
    await asyncio.sleep(sec)        # time.sleep 대신 await로 “양보”
    print(f"[async] {name} 끝")
    return f"{name}-result"

async def main():
    start = asyncio.get_event_loop().time()
    r1 = await fetch_async("A")     # 아직은 동시 아님(그냥 async를 await으로 순차 실행)
    r2 = await fetch_async("B")
    r3 = await fetch_async("C")
    print("결과:", r1, r2, r3)
    print("총 소요:", round(asyncio.get_event_loop().time() - start, 2), "초")

if __name__ == "__main__":
    asyncio.run(main())