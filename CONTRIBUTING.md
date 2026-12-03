# Contributing to ARKHE

## Process
1. Fork el repositorio.
2. Crea una rama: `git checkout -b feat/tu-feature`.
3. Firma tus commits con GPG: `git commit -S -m "feat: descripción"`.
4. Asegúrate de que todos los tests pasen: `pytest -v tests/`.
5. Abre un Pull Request contra `main`.

## Requirements
- Todos los commits deben estar firmados con GPG (el CI lo verifica).
- El PR debe ser aprobado por al menos 1 revisor humano.
- Los 4 checks del CI (Guardian-01, Guardian-02, Guardian-03, CodeQL) deben estar en verde.

## License
Al contribuir, aceptas que tu contribución se licencie bajo CC BY-NC-ND 4.0.
