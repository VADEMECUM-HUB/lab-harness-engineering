# Spec 001 · Impuesto IGIC en pedidos a Canarias

## Objetivo (2 líneas)
Aplicar `IGIC 7%` en envíos a Canarias (`ES-CN`) en lugar de `IVA 21%`, manteniendo el cálculo
exacto con redondeo a 2 decimales y validación de importes negativos o regiones no soportadas.

## Archivos en alcance
- `tax_helper.py`
- `test_tax_helper.py`

## Qué NO debe tocarse
- No modificar `check_harness.py` ni `AGENTS.md`.
- No añadir librerías de terceros ni cambiar la firma `calcular_total(base_eur, region)`.

## Comando exacto de verificación
```bash
python demos/c17-harness/check_harness.py
```
Criterio de terminado: `6/6` tests en estado `PASS`, `0` secretos detectados y `HARNESS CHECK: PASS`.
