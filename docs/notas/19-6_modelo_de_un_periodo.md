# Notas: sección 19.6, Modelo estocástico de un periodo para productos perecederos

> Notas de apoyo. La lectura del libro (p. 961) es la fuente; verificar la notación.

**Situación.** Se pide una sola vez antes de conocer la demanda *D* (aleatoria). Lo que sobra pierde valor; lo que falta es venta perdida. Es el caso del pan.

**Costos (notación del libro)**
- *c*: costo unitario de compra o producción.
- *p*: costo unitario de faltante (ingreso perdido más daño a la relación con el cliente).
- *h*: costo unitario por unidad que sobra (almacenaje o desecho, menos valor de rescate).

**Resultado.** La cantidad óptima *y\** (sin inventario inicial) cumple

$$P(D \le y^*) = \frac{p - c}{p + h}$$

Ese cociente es la **razón crítica**. Se pide el cuantil de la demanda que corresponde a la razón crítica, no la media.

**Ejemplo con dos razones críticas distintas (números inventados).** Demanda normal con media 100 y desviación 20, *h* = 1, *c* = 10.

| Caso | p | Razón crítica | z | y\* = 100 + 20z |
|---|---|---|---|---|
| Margen bajo | 18 | 8/19 = 0.421 | −0.199 | ≈ 96 |
| Margen alto | 30 | 20/31 = 0.645 | 0.372 | ≈ 107 |

Con la misma demanda, el margen cambia el pedido óptimo en 11 unidades. Un pronóstico "perfecto" de la media (100) no es la decisión óptima en ninguno de los dos casos.

**Lo que importa para la tesis.** Minimizar el costo esperado del modelo de un periodo equivale a minimizar una pérdida asimétrica (la pérdida cuantílica o *pinball*) en el nivel de la razón crítica. El MAE es esa misma pérdida con razón crítica 0.5. Por eso un método con mejor MAPE o MAE puede salir peor en costo cuando la razón crítica está lejos de 0.5. Esa es la razón crítica que el reporte dice que va a "reencontrar con otro nombre".

**Para los problemas 5 y 6.** Identificar *c*, *p*, *h* en el enunciado, calcular la razón crítica y luego buscar el cuantil en la distribución que dé el problema (en una uniforme es directo; en una normal, con la tabla de z).
