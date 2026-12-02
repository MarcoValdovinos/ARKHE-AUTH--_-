import json
import json
import datetime
from core.signer.signer import sign_artifact
from core.verifier.verifier import verify_receipt

def test_ai_audit_sign():
    import pathlib
    import core.signer.signer as S
    S.KEY_DIR = pathlib.Path.home() / ".arkhe" / "keys"
    S.KEY_DIR.mkdir(parents=True, exist_ok=True)
    try:
        S.generate_keypair()
    except Exception:
        pass
    def fixed(name=None, path=None):
        import pathlib as P2
        from cryptography.hazmat.primitives import serialization
        base = pathlib.Path.home() / ".arkhe" / "keys"
        base.mkdir(parents=True, exist_ok=True)
        cands = list(base.glob("*.pem"))
        p = cands[0] if cands else base / "sk.pem"
        data = p.read_bytes()
        return serialization.load_pem_private_key(data, password=None)
    S.load_sk = fixed
    payload = json.dumps({"msg": "test"}, sort_keys=True).encode("utf-8")
    r = S.sign_artifact(payload)
    assert r is not None
