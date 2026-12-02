import hashlib, subprocess, pathlib
def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()
def sign_file(path, key_id="ARKHE-CI-SIGN"):
    out = f"{path}.asc"
    r = subprocess.run(["gpg", "--local-user", key_id, "--detach-sign", "--armor", "-o", out, path], capture_output=True, text=True)
    return r.returncode == 0, r.stderr, out
if __name__ == "__main__":
    import sys
    print(sha256_file(sys.argv[1]))
