import pathlib
p = pathlib.Path("pyproject.toml")
t = p.read_text()
old = "dependencies = []"
deps = [
  "fastapi>=0.115.6",
  "uvicorn[standard]>=0.34.0",
  "httpx>=0.28.1",
  "mcp<2",
  "pyyaml",
  "dilithium-py>=1.5.1",
  "typer",
  "starlette>=1.3.1",
]
new = "dependencies = [\n" + "\n".join("  \"" + d + "\"," for d in deps) + "\n]"
assert old in t
p.write_text(t.replace(old, new))
print("OK")
