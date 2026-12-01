# Syntetos y Boylan (2005)
*The accuracy of intermittent demand estimates.* International Journal of Forecasting 21(2), 303–314.

> Borrador. Verificar cifras contra el artículo.

**1. Qué problema atacan.** Cómo pronosticar demanda intermitente (muchos periodos en cero, como en refacciones), donde los métodos usuales fallan y el método estándar de Croston tiene un sesgo conocido.

**2. Con qué datos.** Demanda mensual real de unas 3,000 piezas (SKU) de la industria automotriz, alrededor de dos años de historia.

**3. Qué hicieron.** Compararon cuatro métodos: promedio móvil simple, suavizamiento exponencial simple, el método de Croston y su propuesta corregida, la aproximación de Syntetos y Boylan (SBA), que multiplica el pronóstico de Croston por un factor (1 − α/2) para quitarle el sesgo. Midieron con varias medidas, incluidas el error medio (sesgo), una medida relativa geométrica (RGRMSE) y el porcentaje de veces que cada método es el mejor. SBA fue el más preciso en conjunto.

**4. Qué le falta.**
- La comparación es de precisión, no de inventario. No muestra si el método más preciso también da menos faltantes o menos exceso en un sistema de reorden (los autores lo estudian en trabajos posteriores).
- El sector es uno solo (automotriz) y la demanda mensual. No hay productos perecederos.
- Ofrece pronósticos puntuales; un inventario necesita también la distribución (la variabilidad) de la demanda.

**5. Qué le preguntaría a los autores.** *(Ideas de partida; reemplazar por la propia.)*
- Si un método es más preciso pero no reduce el costo de inventario, ¿en qué sentido es mejor? ¿Qué medida de error usarían para que precisión y costo coincidan?
- ¿Las medidas porcentuales tienen algún sentido cuando la mayoría de los periodos tienen demanda cero?
