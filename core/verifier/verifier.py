import hashlib, subprocess, json, pathlib
def verify_sha256(path, expected):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest() == expected
def verify_gpg(sig, data):
    r = subprocess.run(["gpg", "--verify", sig, data], capture_output=True, text=True)
    return r.returncode == 0
def verify_traceability(trace_path="arkhe-global/vault/traceability.json"):
    d = json.loads(pathlib.Path(trace_path).read_text())
    ok = True
    for a in d["artifacts"]:
        p = a["path"]
        if not verify_sha256(p, a["sha256"]):
            print(f"FALLO {p}")
            ok = False
    return ok
if __name__ == "__main__":
    print("traceability OK" if verify_traceability() else "traceability FALLO")
