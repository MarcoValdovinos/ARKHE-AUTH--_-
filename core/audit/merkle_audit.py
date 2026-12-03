import hashlib, json
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
@dataclass
class AuditEntry:
    timestamp: str
    artifact_hash: str
    signer: str
    signature_hash: str
    metadata: dict
def hash_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()
def new_entry(payload: bytes, signature: bytes, signer: str = "ARKHE-AUTH", metadata: dict = None) -> AuditEntry:
    return AuditEntry(timestamp=datetime.now(timezone.utc).isoformat(), artifact_hash=hash_bytes(payload), signer=signer, signature_hash=hash_bytes(signature), metadata=metadata or {})
def merkle_root(entries: list) -> str:
    return hash_bytes(json.dumps([asdict(e) for e in entries], sort_keys=True).encode()) if entries else hash_bytes(b"empty")
