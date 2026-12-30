"""Cálculo fiscal simple para la demo de Harness Engineering (C·17)."""

RATES = {
    "ES-PEN": ("IVA", 0.21),
    "ES-BAL": ("IVA", 0.21),
    "ES-CN": ("IGIC", 0.07),
}


def calcular_total(base_eur: float, region: str = "ES-PEN") -> dict:
    """Devuelve desglose fiscal validado para la región indicada."""
    if base_eur < 0:
        raise ValueError("La base imponible no puede ser negativa.")
    code = region.strip().upper()
    if code not in RATES:
        raise ValueError(f"Región no soportada: {region}")
    tax_name, rate = RATES[code]
    tax_eur = round(base_eur * rate, 2)
    total_eur = round(base_eur + tax_eur, 2)
    return {
        "region": code,
        "tax_name": tax_name,
        "rate_pct": round(rate * 100, 1),
        "base_eur": round(base_eur, 2),
        "tax_eur": tax_eur,
        "total_eur": total_eur,
    }
