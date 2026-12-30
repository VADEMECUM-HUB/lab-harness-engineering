# AGENTS.md — Guía del arnés (demo C·17)

## Arquitectura
- `tax_helper.py`: cálculo de impuestos España (`IVA 21%` península/Baleares, `IGIC 7%` Canarias).
- `test_tax_helper.py`: pruebas unitarias con `unittest` (stdlib, sin dependencias externas).
- `check_harness.py`: puerta rápida de arnés (estructura + escaneo de secretos + tests).
- `specs/`: especificaciones ejecutables previas a cada cambio.

## Comandos exactos
- Verificar todo el arnés: `python demos/c17-harness/check_harness.py`
- Solo tests unitarios: `python -m unittest demos/c17-harness/test_tax_helper.py -v`

## Reglas y prohibiciones
1. Lee la spec correspondiente en `specs/` antes de editar código.
2. No añadas dependencias externas ni modifiques archivos fuera de alcance.
3. Prohibido commitear claves API (`sk-...`), tokens o archivos `.env`.
4. Todo fallo repetido debe convertirse en un nuevo test o regla concisa aquí.
