# Preentrega 2 — Adquisición y normalización con pandas

Datos sintéticos; no contienen transacciones ni clientes reales. ventas.csv contiene 9 filas brutas: 8 operaciones distintas y una fila duplicada deliberada. productos.xlsx es el catálogo.

## Reproducción
Python 3.10+; instalar dependencias con: python -m pip install -r requirements.txt
Ejecutar desde esta carpeta: python prepare.py

El script usa rutas relativas con pathlib, lee CSV/Excel, normaliza tipos, elimina duplicados, verifica la cardinalidad muchos-a-uno, detecta IDs sin catálogo, calcula total_venta y escribe ventas_limpias.parquet. Falla explícitamente si hay claves sin correspondencia o nulos críticos.

