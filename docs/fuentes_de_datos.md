# Fuentes de datos (una página)

| | **1. Grupo Bimbo, Inventory Demand (Kaggle)** | **2. Corporación Favorita (Kaggle)** | **3. Empresa real por contacto propio** *(por definir)* |
|---|---|---|---|
| **Cómo conseguirla** | Cuenta de Kaggle, aceptar reglas de la competencia, descargar `train.csv.zip` (~3 GB descomprimido). | Igual: cuenta de Kaggle y aceptar reglas de *Favorita Grocery Sales Forecasting*. | Contacto directo (familia, práctica profesional, conocidos), carta del programa y acuerdo de confidencialidad. Datos anonimizados. |
| **Qué datos da** | Demanda semanal por agencia, ruta, cliente y producto: unidades vendidas, **unidades devueltas** y demanda ajustada. Más de 100 productos de panificación, ~74 millones de renglones. | Ventas diarias por tienda y artículo (54 tiendas, ~4,000 artículos), promociones, días festivos, precio del petróleo y una **marca de producto perecedero**. | Lo ideal: ventas por SKU y periodo, inventario disponible, faltantes, mermas o devoluciones, costo y precio unitario. |
| **Frecuencia y duración** | Semanal, **solo 7 semanas** (3 a 9). | Diaria, enero 2013 a agosto 2017 (~4.5 años). | Depende de la empresa; mínimo deseable: semanal, 2 años. |
| **Riesgo** | Historia muy corta: no permite ver estacionalidad ni validar con varios orígenes. No está en la lista sugerida del asesor; requiere su visto bueno. No se puede redistribuir. | Ventas, no demanda: los faltantes no se ven (demanda censurada). Base grande (~125 millones de renglones). No tiene costos. | Que no entreguen los datos, que tarden, o que vengan incompletos. Confidencialidad. Es el único caso con **costos reales**, lo que la hace la más valiosa para la tesis. |

**Por qué Bimbo como base principal.** Es la única de las públicas que registra el exceso real (las devoluciones de pan no vendido). Eso es justo la asimetría de costo de la sec. 19.6 observada en datos, no simulada. Su debilidad (7 semanas) puede compensarse usando Favorita como base de respaldo con historia larga y productos perecederos.

> **Pendiente de JP:** llenar la columna 3 con una empresa concreta a la que pueda llegar, qué tendría que hacer para conseguir los datos y qué datos podrían darle.
