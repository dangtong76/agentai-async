import time

def fetch_sync(name, sec=2):
    print(f"[sync] {name} 시작")
    time.sleep(sec)                 # I/O 대기라고 가정
    print(f"[sync] {name} 끝")
    return f"{name}-result"

def main():
    start = time.time()
    r1 = fetch_sync("A")
    r2 = fetch_sync("B")
    r3 = fetch_sync("C")
    print("결과:", r1, r2, r3)
    print("총 소요:", round(time.time() - start, 2), "초")

if __name__ == "__main__":
    main()