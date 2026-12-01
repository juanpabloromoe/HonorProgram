"""Pronósticos clásicos implementados a partir de las ecuaciones del capítulo 20
de Hillier & Lieberman (7a ed.). Sin aprendizaje automático.

Convención: `y` es un arreglo con la demanda observada en el periodo de
entrenamiento (y[0] es el periodo más antiguo). Cada función regresa
  - `ajuste`: pronóstico de un paso hecho ANTES de ver cada y[t] (mismo largo que y)
  - `pronostico`: pronóstico para los `h` periodos posteriores al entrenamiento
"""
from __future__ import annotations

import numpy as np


def ingenuo(y, h):
    """Ingenuo: el pronóstico de cualquier periodo futuro es el último valor observado."""
    y = np.asarray(y, dtype=float)
    ajuste = np.r_[np.nan, y[:-1]]
    return ajuste, np.repeat(y[-1], h)


def ingenuo_estacional(y, h, m):
    """Ingenuo estacional: el pronóstico es el valor observado m periodos antes.

    Para h > m se repite el último ciclo completo observado.
    """
    y = np.asarray(y, dtype=float)
    if len(y) < m:
        raise ValueError(f"Se necesitan al menos m={m} observaciones, hay {len(y)}.")
    ajuste = np.r_[np.full(m, np.nan), y[:-m]]
    ultimo_ciclo = y[-m:]
    pronostico = np.array([ultimo_ciclo[i % m] for i in range(h)])
    return ajuste, pronostico


def suavizamiento_exponencial(y, h, alpha, nivel_inicial=None):
    """Suavizamiento exponencial simple (Hillier & Lieberman, sec. 20.4):

        F_{t+1} = alpha * x_t + (1 - alpha) * F_t

    `nivel_inicial` es F_1, el pronóstico del primer periodo. Si no se da, se usa
    x_1 (la primera observación), que es una de las opciones del libro.
    El pronóstico es plano: el mismo valor para todo el horizonte.
    """
    y = np.asarray(y, dtype=float)
    if not 0 < alpha <= 1:
        raise ValueError("alpha debe estar en (0, 1].")
    F = y[0] if nivel_inicial is None else float(nivel_inicial)
    ajuste = np.empty_like(y)
    for t, x in enumerate(y):
        ajuste[t] = F
        F = alpha * x + (1 - alpha) * F
    return ajuste, np.repeat(F, h)


def suavizamiento_holt(y, h, alpha, beta, nivel_inicial=None, tendencia_inicial=None):
    """Suavizamiento exponencial con tendencia lineal (forma de Holt, sec. 20.6):

        L_t = alpha * x_t + (1 - alpha) * (L_{t-1} + T_{t-1})
        T_t = beta * (L_t - L_{t-1}) + (1 - beta) * T_{t-1}
        pronóstico a k pasos = L_n + k * T_n

    NOTA: el libro escribe estas ecuaciones en términos de "último valor",
    "último pronóstico" y "tendencia estimada". Verificar que la notación de la
    p. 1021 corresponda a esta forma (es la misma idea; puede cambiar cómo se
    inicializa).
    """
    y = np.asarray(y, dtype=float)
    L = y[0] if nivel_inicial is None else float(nivel_inicial)
    T = (y[1] - y[0]) if tendencia_inicial is None else float(tendencia_inicial)
    ajuste = np.empty_like(y)
    for t, x in enumerate(y):
        ajuste[t] = L + T
        L_prev = L
        L = alpha * x + (1 - alpha) * (L + T)
        T = beta * (L - L_prev) + (1 - beta) * T
    return ajuste, L + T * np.arange(1, h + 1)


def mejor_alpha(y, rejilla=np.round(np.arange(0.05, 1.0001, 0.05), 2)):
    """Elige alpha minimizando el error cuadrático de un paso SOLO en entrenamiento."""
    y = np.asarray(y, dtype=float)
    mejores = []
    for a in rejilla:
        ajuste, _ = suavizamiento_exponencial(y, 1, a)
        mejores.append((np.nanmean((y[1:] - ajuste[1:]) ** 2), a))
    return min(mejores)[1]
