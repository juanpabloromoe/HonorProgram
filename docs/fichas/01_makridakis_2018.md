# Makridakis, Spiliotis y Assimakopoulos (2018)
*Statistical and Machine Learning forecasting methods: Concerns and ways forward.* PLoS ONE 13(3): e0194889.

> Borrador. Verificar cifras contra el artículo.

**1. Qué problema atacan.** Si los métodos de aprendizaje automático, que entonces se presentaban como superiores, realmente pronostican mejor que los métodos estadísticos clásicos en series de tiempo univariadas, y a qué costo computacional.

**2. Con qué datos.** Un subconjunto de alrededor de mil series mensuales de la competencia M3 (series de negocios, economía, industria y demografía), con horizonte de 18 meses.

**3. Qué hicieron.** Compararon unos 8 métodos estadísticos (ingenuo, suavizamiento exponencial simple, Holt, tendencia amortiguada, su combinación, Theta, ARIMA, ETS) contra unos 10 de aprendizaje automático (MLP, redes bayesianas, RBF, GRNN, KNN, CART, SVR, procesos gaussianos, RNN, LSTM). Midieron precisión con sMAPE y MASE y además el tiempo de cómputo. También probaron preprocesamientos (Box-Cox, desestacionalizar, quitar tendencia). Resultado: los estadísticos ganaron en todos los horizontes, y varios métodos de aprendizaje automático no superaron al ingenuo estacional; además costaron mucho más cómputo.

**4. Qué le falta.**
- Series mensuales, cortas y agregadas. No es el mundo de la demanda diaria o semanal por producto y tienda, donde después (M4, M5) los modelos globales como LightGBM sí ganaron.
- Cada modelo de aprendizaje automático se entrena serie por serie. No se aprovechan muchas series a la vez ni variables externas.
- Todo se mide con errores estadísticos (sMAPE, MASE). Nunca se pregunta qué decisión se toma con el pronóstico ni cuánto cuesta equivocarse.

**5. Qué le preguntaría a los autores.** *(Ideas de partida; reemplazar por la propia.)*
- Si el ranking de métodos se calculara con el costo de inventario que genera cada pronóstico en lugar del sMAPE, ¿seguirían ganando los estadísticos?
- ¿Sus conclusiones cambian para demanda intermitente de productos perecederos, donde el error de exceso y el de faltante cuestan distinto?
