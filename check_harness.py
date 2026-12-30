#!/usr/bin/env python3
"""Comprobación rápida del arnés C·17 (AGENTS.md + escaneo de secretos + unit tests).
Uso: python demos/c17-harness/check_harness.py
"""
import io
import re
import sys
import unittest
from pathlib import Path

BASE = Path(__file__).resolve().parent
SECRET_RE = re.compile(r"sk-[a-zA-Z0-9]{16,}|ghp_[a-zA-Z0-9]{20,}")


def main():
    sys.path.insert(0, str(BASE))
    agents = BASE / "AGENTS.md"
    spec = BASE / "specs" / "001-igic-canarias.md"
    agents_lines = len(agents.read_text(encoding="utf-8").splitlines()) if agents.exists() else 0
    spec_ok = spec.exists()

    # Escaneo de secretos
    leaks = []
    for p in BASE.rglob("*"):
        if p.is_file() and p.suffix in {".py", ".md", ".yml", ".json"}:
            if SECRET_RE.search(p.read_text(encoding="utf-8", errors="ignore")):
                leaks.append(p.name)

    # Ejecutar tests unitarios
    stream = io.StringIO()
    loader = unittest.TestLoader()
    suite = loader.discover(str(BASE), pattern="test_*.py")
    runner = unittest.TextTestRunner(stream=stream, verbosity=1)
    result = runner.run(suite)

    passed = result.testsRun - len(result.failures) - len(result.errors)
    ok = (agents_lines > 0 and agents_lines <= 40) and spec_ok and (len(leaks) == 0) and result.wasSuccessful()

    print("=== C·17 Harness Check ===")
    print(f"AGENTS.md:        {'OK' if 0 < agents_lines <= 40 else 'FAIL'} ({agents_lines} líneas, límite 40)")
    print(f"Spec ejecutable:  {'OK' if spec_ok else 'FAIL'} (specs/001-igic-canarias.md)")
    print(f"Secretos/tokens:  {'OK' if not leaks else 'FAIL'} ({len(leaks)} detectados)")
    print(f"Unit tests:       {passed}/{result.testsRun} PASS")
    print(f"HARNESS CHECK:    {'PASS' if ok else 'FAIL'}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
