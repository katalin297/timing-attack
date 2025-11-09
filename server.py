import os, time, hmac, hashlib
from flask import Flask, request, abort

app = Flask(__name__)
SECRET = os.urandom(16)  # unknown to attacker

def insecure_compare(a: bytes, b: bytes, delay: float = 0.002) -> bool:
    if len(a) != len(b):
        return False
    for x, y in zip(a, b):
        if x != y:
            return False
        time.sleep(delay)  # leaks progress
    return True

@app.get("/check")
def check():
    msg = request.args.get("msg", "", type=str).encode()
    sig = request.args.get("sig", "", type=str).encode()
    expected = hmac.new(SECRET, msg, hashlib.sha256).hexdigest().encode()
    if insecure_compare(sig, expected):
        return "OK\n", 200
    return abort(403)

if __name__ == "__main__":
    app.run("127.0.0.1", 5000, debug=False)
