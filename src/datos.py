"""Carga del archivo train.csv de Grupo Bimbo Inventory Demand (Kaggle).

El archivo completo tiene ~74 millones de renglones (~3 GB). Se lee por partes
y se agrega a series semanales por (Agencia_ID, Producto_ID), que es lo que
usa el cuaderno. El resultado se guarda en data/processed/ para que las
siguientes corridas sean rápidas.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
CRUDO = RAIZ / "data" / "raw"
PROCESADO = RAIZ / "data" / "processed"
ARCHIVO_SERIES = PROCESADO / "demanda_semanal_agencia_producto.csv.gz"
ARCHIVO_RESUMEN = PROCESADO / "resumen_train.json"

COLUMNAS = {
    "Semana": "int8",
    "Agencia_ID": "int32",
    "Cliente_ID": "int64",
    "Producto_ID": "int32",
    "Venta_uni_hoy": "int32",
    "Dev_uni_proxima": "int32",
    "Demanda_uni_equil": "int32",
}


def _buscar_train():
    for nombre in ("train.csv", "train.csv.zip"):
        p = CRUDO / nombre
        if p.exists():
            return p
    raise FileNotFoundError(
        "No encontré data/raw/train.csv ni data/raw/train.csv.zip. "
        "Descárgalo de https://www.kaggle.com/c/grupo-bimbo-inventory-demand/data "
        "(ver data/README.md)."
    )


def construir_series(tam_parte=5_000_000, forzar=False):
    """Agrega train.csv a demanda semanal por agencia-producto y calcula un resumen."""
    if ARCHIVO_SERIES.exists() and ARCHIVO_RESUMEN.exists() and not forzar:
        return
    PROCESADO.mkdir(parents=True, exist_ok=True)
    ruta = _buscar_train()
    partes = []
    n = 0
    agencias, productos, clientes, semanas = set(), set(), set(), set()
    venta = devol = demanda = ceros = 0
    for parte in pd.read_csv(ruta, usecols=list(COLUMNAS), dtype=COLUMNAS, chunksize=tam_parte):
        n += len(parte)
        agencias.update(parte["Agencia_ID"].unique())
        productos.update(parte["Producto_ID"].unique())
        clientes.update(parte["Cliente_ID"].unique())
        semanas.update(parte["Semana"].unique())
        venta += int(parte["Venta_uni_hoy"].sum())
        devol += int(parte["Dev_uni_proxima"].sum())
        demanda += int(parte["Demanda_uni_equil"].sum())
        ceros += int((parte["Demanda_uni_equil"] == 0).sum())
        partes.append(
            parte.groupby(["Agencia_ID", "Producto_ID", "Semana"], as_index=False)[
                ["Venta_uni_hoy", "Dev_uni_proxima", "Demanda_uni_equil"]
            ].sum()
        )
    series = (
        pd.concat(partes)
        .groupby(["Agencia_ID", "Producto_ID", "Semana"], as_index=False)
        .sum()
    )
    series.to_csv(ARCHIVO_SERIES, index=False)
    resumen = {
        "renglones": n,
        "semanas": sorted(int(s) for s in semanas),
        "agencias": len(agencias),
        "productos": len(productos),
        "clientes": len(clientes),
        "unidades_vendidas": venta,
        "unidades_devueltas": devol,
        "demanda_ajustada": demanda,
        "renglones_con_demanda_cero": ceros,
    }
    ARCHIVO_RESUMEN.write_text(json.dumps(resumen, indent=2, ensure_ascii=False))


def cargar_series():
    """Regresa una tabla ancha: un renglón por (Agencia_ID, Producto_ID),
    una columna por semana, con 0 donde no hubo registro (sin registro = sin demanda)."""
    construir_series()
    largo = pd.read_csv(ARCHIVO_SERIES)
    ancho = largo.pivot_table(
        index=["Agencia_ID", "Producto_ID"], columns="Semana",
        values="Demanda_uni_equil", aggfunc="sum", fill_value=0,
    )
    return largo, ancho


def cargar_resumen():
    construir_series()
    return json.loads(ARCHIVO_RESUMEN.read_text())


def nombres_productos():
    """Nombres de producto si data/raw/producto_tabla.csv(.zip) existe; si no, None."""
    for nombre in ("producto_tabla.csv", "producto_tabla.csv.zip"):
        p = CRUDO / nombre
        if p.exists():
            t = pd.read_csv(p)
            return dict(zip(t["Producto_ID"], t["NombreProducto"]))
    return None
