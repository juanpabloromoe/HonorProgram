# Datos

Base: **Grupo Bimbo Inventory Demand** (Kaggle, 2016).
https://www.kaggle.com/c/grupo-bimbo-inventory-demand/data

Los datos no se suben al repositorio (las reglas de la competencia no permiten redistribuirlos y `train.csv` pesa ~3 GB).

## Cómo obtenerlos
1. Entrar a Kaggle con su cuenta y aceptar las reglas de la competencia (pestaña *Rules*).
2. Descargar `train.csv.zip` y `producto_tabla.csv.zip`.
3. Copiarlos, sin descomprimir, a `data/raw/`.

Alternativa por terminal, con el token de Kaggle configurado:
```
kaggle competitions download -c grupo-bimbo-inventory-demand -f train.csv.zip -p data/raw
kaggle competitions download -c grupo-bimbo-inventory-demand -f producto_tabla.csv.zip -p data/raw
```

## Qué contiene `train.csv`
Un renglón por semana, agencia, canal, ruta, cliente y producto, semanas 3 a 9 (7 semanas).

| Columna | Significado |
|---|---|
| Semana | Número de semana (3 a 9) |
| Agencia_ID | Centro de distribución |
| Canal_ID, Ruta_SAK | Canal de venta y ruta de reparto |
| Cliente_ID, Producto_ID | Tienda y producto |
| Venta_uni_hoy / Venta_hoy | Unidades / pesos vendidos en la semana |
| Dev_uni_proxima / Dev_proxima | Unidades / pesos devueltos la semana siguiente |
| Demanda_uni_equil | Demanda ajustada (la variable a pronosticar) |

`data/processed/` se llena sola la primera vez que corre el cuaderno.
