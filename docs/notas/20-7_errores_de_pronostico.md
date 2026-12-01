# Notas: sección 20.7, Errores de pronóstico

> Notas de apoyo. La lectura del libro (p. 1025) es la fuente; verificar la notación.

**Error de pronóstico** del periodo *t*: $e_t = x_t - F_t$ (real menos pronóstico). El libro trabaja con su valor absoluto o su cuadrado.

**Las dos medidas del libro**
- **MAD** (desviación absoluta media) $= \frac{1}{n}\sum |e_t|$. Es el MAE del cuaderno.
- **MSE** (error cuadrático medio) $= \frac{1}{n}\sum e_t^2$. Su raíz es el RMSE del cuaderno.

El MSE castiga más los errores grandes. MAD y MSE están en las unidades de la serie, así que no se pueden promediar entre productos de escalas distintas.

**Medida que pide el proyecto y no está en el libro**
- **MAPE** $= \frac{100}{n}\sum \left|\frac{e_t}{x_t}\right|$. Sin escala, pero no está definido si $x_t = 0$ y explota si $x_t$ es pequeño. En Bimbo hay muchas semanas con demanda 0.

**Ejemplo numérico (inventado)**

| t | real | pronóstico | e | \|e\| | e² | \|e\|/real |
|---|---|---|---|---|---|---|
| 1 | 100 | 90 | 10 | 10 | 100 | 0.10 |
| 2 | 80 | 95 | −15 | 15 | 225 | 0.19 |
| 3 | 120 | 110 | 10 | 10 | 100 | 0.08 |

MAD = 11.67, MSE = 141.67 (RMSE = 11.90), MAPE = 12.4 %.

**Lo que importa para la tesis.** Las tres medidas tratan igual un error de +10 que uno de −10. En inventario no cuestan igual: 10 panes de más se devuelven; 10 de menos son ventas perdidas. Ninguna de estas medidas ve esa diferencia. Además, cada medida premia un pronóstico distinto: el MAD lo minimiza la **mediana** de la demanda y el MSE la **media**. Ninguno elige el **cuantil** que pide el modelo de inventario (ver notas de 19.6).
