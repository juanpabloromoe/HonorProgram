"""Medidas de error de pronóstico (Hillier & Lieberman, sec. 20.7) y una
función de costo asimétrico tipo modelo de un periodo (sec. 19.6)."""
from __future__ import annotations

import numpy as np


def mae(real, pron):
    """Error absoluto medio (el libro lo llama MAD)."""
    e = np.asarray(real, float) - np.asarray(pron, float)
    return float(np.mean(np.abs(e)))


def rmse(real, pron):
    """Raíz del error cuadrático medio (raíz del MSE del libro)."""
    e = np.asarray(real, float) - np.asarray(pron, float)
    return float(np.sqrt(np.mean(e ** 2)))


def mape(real, pron):
    """Error porcentual absoluto medio, en %.

    El MAPE no está definido cuando la demanda real es 0. Esos periodos se
    excluyen y se reporta cuántos se excluyeron. Esto es un problema real en
    Bimbo (demanda intermitente) y es parte de la discusión de la sec. 20.7.
    Regresa (mape, n_excluidos).
    """
    real = np.asarray(real, float)
    pron = np.asarray(pron, float)
    ok = real != 0
    if not ok.any():
        return float("nan"), int((~ok).sum())
    return float(100 * np.mean(np.abs((real[ok] - pron[ok]) / real[ok]))), int((~ok).sum())


def costo_asimetrico(real, pron, c_faltante, c_exceso):
    """Costo total si se ordena exactamente lo pronosticado:
    cada unidad que falta cuesta c_faltante y cada unidad que sobra c_exceso.
    Con c_faltante != c_exceso, dos pronósticos con el mismo MAE pueden costar distinto.
    """
    real = np.asarray(real, float)
    pron = np.asarray(pron, float)
    faltante = np.clip(real - pron, 0, None)
    exceso = np.clip(pron - real, 0, None)
    return float(np.sum(c_faltante * faltante + c_exceso * exceso))
