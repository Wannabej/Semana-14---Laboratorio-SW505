# sw505-c13 — Calculadora Modular

## Diseño General
Este proyecto implementa una biblioteca aritmética ligera en Python diseñada bajo principios de modularidad, validación explícita de precondiciones y automatización reproducible. Las operaciones matemáticas se agrupan en `src/calculadora.py` como funciones puras sin estado compartido, lo que facilita tanto las pruebas unitarias aisladas en `tests/` como el análisis estático y la generación automática de documentación de API en `docs/`.

## Ejecución del pipeline local
```bash
.\.venv\Scripts\python.exe build.py
```
