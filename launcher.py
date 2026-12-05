#!/usr/bin/env python3
import sys, hashlib, base64, argparse
from pathlib import Path

VERSION = "1.1.2"

def cmd_version(args):
    print(f"arkhe-auth {VERSION}")
    return 0

def cmd_demo(args):
    print("ARKHE-AUTH Demo")
    print("=" * 50)
    try:
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
        from cryptography.hazmat.primitives import serialization
    except ImportError:
        print("ERROR: pip install cryptography")
        return 1
    doc = Path("demo-document.txt")
    doc.write_text("ARKHE-AUTH demo document\n")
    print(f"[1/4] Created {doc} ({doc.stat().st_size} bytes)")
    h = hashlib.sha256(doc.read_bytes()).hexdigest()
    print(f"[2/4] SHA-256: {h[:32]}...")
    key = Ed25519PrivateKey.generate()
    sig = key.sign(doc.read_bytes())
    key_path = Path("demo-key.pem")
    key_path.write_bytes(key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()))
    sig_path = Path("demo-document.txt.sig")
    sig_path.write_text(base64.b64encode(sig).decode())
    print(f"[3/4] Signed with Ed25519")
    key.public_key().verify(sig, doc.read_bytes())
    print(f"[4/4] VERIFIED")
    print()
    print(f"Result: signature is valid for {doc}")
    print(f"Hash:   {h}")
    return 0

def cmd_sign(args):
    try:
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
        from cryptography.hazmat.primitives import serialization
    except ImportError:
        print("ERROR: pip install cryptography")
        return 1
    f = Path(args.file)
    if not f.exists():
        print(f"ERROR: {f} not found")
        return 1
    key_path = Path(args.key)
    if key_path.exists():
        key = serialization.load_pem_private_key(key_path.read_bytes(), password=None)
    else:
        key = Ed25519PrivateKey.generate()
        key_path.write_bytes(key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()))
        print(f"Generated new key: {key_path}")
    sig = key.sign(f.read_bytes())
    sig_path = Path(str(f) + ".sig")
    sig_path.write_text(base64.b64encode(sig).decode())
    h = hashlib.sha256(f.read_bytes()).hexdigest()
    print(f"Signed: {f}")
    print(f"Sig:    {sig_path}")
    print(f"Hash:   {h}")
    return 0

def cmd_verify(args):
    try:
        from cryptography.hazmat.primitives import serialization
    except ImportError:
        print("ERROR: pip install cryptography")
        return 1
    f = Path(args.file)
    s = Path(args.sig)
    k = Path(args.key)
    for p in [f, s, k]:
        if not p.exists():
            print(f"ERROR: {p} not found")
            return 1
    sig = base64.b64decode(s.read_text())
    key = serialization.load_pem_private_key(k.read_bytes(), password=None)
    try:
        key.public_key().verify(sig, f.read_bytes())
        print(f"VERIFIED: {f}")
        return 0
    except Exception:
        print(f"INVALID: signature does not match {f}")
        return 1

def main():
    p = argparse.ArgumentParser(prog="arkhe-auth")
    sub = p.add_subparsers(dest="cmd")
    sub.add_parser("version").set_defaults(func=cmd_version)
    sub.add_parser("demo").set_defaults(func=cmd_demo)
    sp = sub.add_parser("sign")
    sp.add_argument("file")
    sp.add_argument("--key", default="arkhe-key.pem")
    sp.set_defaults(func=cmd_sign)
    vp = sub.add_parser("verify")
    vp.add_argument("file")
    vp.add_argument("sig")
    vp.add_argument("--key", default="arkhe-key.pem")
    vp.set_defaults(func=cmd_verify)
    args = p.parse_args()
    if not args.cmd:
        p.print_help()
        return 0
    return args.func(args)

if __name__ == "__main__":
    sys.exit(main())
