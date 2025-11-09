# Timing Attack on Naive HMAC Verification

**Summary:** We demonstrate a practical timing side-channel against a naive byte-by-byte HMAC check, recover the full SHA-256 signature over HTTP using only response timings, and show how a constant-time compare (`hmac.compare_digest`) eliminates the leak.

## Research question
*How much timing leakage does a naive per-byte comparison introduce, and how reliably can an attacker recover a 64-hex-char HMAC over HTTP under small artificial delays and network noise?*

## Threat model
- **Attacker:** Remote client who can send repeated requests and measure response time with ms precision.
- **Target:** A web endpoint that compares user-supplied `sig` with the true HMAC using a naive loop that returns early on mismatch and sleeps after matched bytes.
- **Asset:** The secret HMAC value (or equivalently, an oracle that validates the correct signature).

## How the attack works (intuition)
A naive verifier often compares byte-by-byte and returns on the first mismatch. If there’s any per-matched-byte delay (intentional or due to micro-architectural effects), **partial correctness takes longer**, leaking how many leading bytes are right. We exploit this to guess the next hex nibble at each position.

