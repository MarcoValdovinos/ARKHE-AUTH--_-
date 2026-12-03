import pathlib
p = pathlib.Path('pyproject.toml')
t = p.read_text()
t = t.replace('1.0.5', '1.0.24')
p.write_text(t)
print('OK')
