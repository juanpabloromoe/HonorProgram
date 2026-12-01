# Programa de Honores: pronóstico de demanda e inventarios

Repositorio del proyecto. Semestre 1: métodos clásicos y teoría de inventarios, **sin aprendizaje automático**.

## Estructura
| Ruta | Contenido |
|---|---|
| `notebooks/01_bimbo_pronosticos_base.ipynb` | Entregable de cómputo: descripción de la base, 10 series, ventana de prueba, ingenuo, ingenuo estacional, suavizamiento exponencial, MAE/MAPE/RMSE |
| `src/pronosticos.py` | Métodos implementados desde las ecuaciones del cap. 20 (Hillier & Lieberman) |
| `src/metricas.py` | MAE, RMSE, MAPE y costo asimétrico |
| `src/datos.py` | Carga y agregación de `train.csv` |
| `tests/` | Pruebas: un ejemplo calculado a mano y comparación exacta contra `statsmodels` |
| `data/` | Instrucciones para descargar los datos (no se versionan) |
| `docs/fichas/` | Fichas de los tres artículos |
| `docs/fuentes_de_datos.md` | Una página sobre tres fuentes de datos |
| `docs/pregunta_de_investigacion.md` | Primer intento de pregunta |
| `docs/notas/` | Notas de estudio de las secciones 20.7 y 19.6 |

## Cómo correrlo
```
pip install -r requirements.txt
pytest -q                       # verifica las implementaciones
jupyter lab notebooks/01_bimbo_pronosticos_base.ipynb   # Run All
```
Antes hay que poner los datos en `data/raw/` (ver `data/README.md`).

Los problemas a mano (punto 3 del reporte inicial) se entregan escaneados por separado.
