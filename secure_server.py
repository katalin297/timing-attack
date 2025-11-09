import os, hmac, hashlib
from flask import Flask, request, abort

app = Flask(__name__)
SECRET = os.urandom(16)

@app.get("/check")
def check():
    msg = request.args.get("msg", "", type=str).encode()
    sig = request.args.get("sig", "", type=str).encode()
    expected = hmac.new(SECRET, msg, hashlib.sha256).hexdigest().encode()
    # constant-time comparison
    if hmac.compare_digest(sig, expected):
        return "OK\n", 200
    return abort(403)

if __name__ == "__main__":
    app.run("127.0.0.1", 5000, debug=False)
