# Petropoulos et al. (2022)
*Forecasting: theory and practice.* International Journal of Forecasting 38(3), 705–871.
Solo las secciones sobre evaluación de pronósticos y sobre pronóstico para decisiones de inventario.

> Borrador. Verificar contra las secciones correspondientes del artículo.

**1. Qué problema atacan.** Es una revisión enciclopédica escrita por decenas de autores. En las secciones leídas: cómo evaluar un pronóstico de forma correcta, y cómo debe pronosticarse cuando el pronóstico alimenta una decisión de inventario.

**2. Con qué datos.** No es un estudio empírico propio. Resume la literatura y los resultados de las competencias M (M3, M4, M5) y estudios de empresas.

**3. Qué hicieron.** En evaluación: describen las medidas de error y sus defectos (el MAPE no está definido con demanda cero y castiga distinto el exceso que el faltante; las medidas con escala no permiten promediar entre series; las medidas escaladas como MASE resuelven parte de esto), la evaluación de pronósticos probabilísticos (pérdida cuantílica o *pinball*, CRPS) y la validación fuera de muestra con orígenes móviles. En inventarios: el pronóstico debe juzgarse por sus consecuencias (nivel de servicio, inventario promedio, costo), y lo que importa para fijar el inventario de seguridad es la distribución del error, no solo su promedio.

**4. Qué le falta.**
- Por ser una revisión, plantea la desconexión entre precisión y costo pero no la mide en un caso concreto.
- Queda abierto cuándo, en la práctica, elegir el modelo por error estadístico lleva a una decisión de inventario distinta de elegirlo por costo.

**5. Qué le preguntaría a los autores.** *(Ideas de partida; reemplazar por la propia.)*
- Si una empresa solo puede reportar una medida de error, ¿cuál recomendarían para un producto perecedero con razón crítica alta: una medida simétrica, o una pérdida cuantílica fijada en esa razón crítica?
- ¿Hay evidencia de en cuántos casos la selección de modelo por MAPE y por costo da modelos distintos?
