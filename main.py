import base64
import hashlib
import sys
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

prefix = sys.argv[1].lower()

print(f"[*] orca-vanity started")
print(f"[+] target prefix: {prefix}")

try:
    counter = 0
    while True:
        counter += 1
        key = Ed25519PrivateKey.generate()
        pub = key.public_key().public_bytes_raw()
        h = hashlib.sha3_256(b".onion checksum" + pub + b"\x03").digest()
        onion = base64.b32encode(pub + h[:2] + b"\x03").decode().lower()
        if counter % 1000 == 0:
            print(f"\r[*] status: {counter:,} keys generated, no match yet", end="", flush=True)
        if onion.startswith(prefix):
            print()
            print(f"[+] MATCH FOUND after {counter:,} attempts")
            print(f"[+] onion address: {onion}.onion")
            priv = base64.b64encode(b"ED25519-V3" + key.private_bytes_raw()).decode()
            with open(prefix + ".onion.key", "w") as f:
                f.write("== ed25519v1-secret: type0 ==\n" + priv + "\n")
            print(f"[+] private key saved: {prefix}.onion.key")
            print("[!] never share or transmit the private key file")
            break
except KeyboardInterrupt:
    print(f"\n[-] aborted by user after {counter:,} attempts")
    sys.exit(1)
