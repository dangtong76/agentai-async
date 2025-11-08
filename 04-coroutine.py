import asyncio

async def hello():
    print("Hello async!")
    return "done"

async def main():
    result = await hello()   # 실행 + 결과 대기
    print(result)

if __name__ == "__main__":
    asyncio.run(main())

