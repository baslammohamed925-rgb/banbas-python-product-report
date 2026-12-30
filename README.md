# BANBAS Product Report · Python

Proyecto personal de aprendizaje: análisis de datos de productos desde un CSV, validación de entradas y cálculo de margen bruto orientativo.

## Qué hace
- Lee datos CSV y comprueba las columnas y los importes.
- Calcula el beneficio estimado: precio - coste - transporte.
- Ordena los productos por margen porcentual y avisa de las filas inválidas.
- Usa Decimal para operaciones monetarias y unittest para verificar la lógica.

## Cómo ejecutar
Solo necesitas Python 3; no requiere paquetes externos.

```bash
python3 product_report.py
python3 product_report.py --self-test
```

También admite un CSV propio: `python3 product_report.py products.csv`. Columnas: `product,cost,shipping,price` (importes en euros, con punto decimal).

## Resultado de la demo
| Producto | Beneficio estimado | Margen |
|---|---:|---:|
| Resistance bands | 9,40 € | 47,24 % |
| Yoga mat | 13,40 € | 44,82 % |
| Water bottle | -1,00 € | -12,50 % |

**Prueba del 30/12/2026:** tres filas válidas, una inválida detectada y tres tests unitarios superados. Ejecutado localmente en VS Code.

Los datos son ficticios. El margen no incluye IVA, comisiones, devoluciones ni publicidad; no es una predicción de beneficio neto.

## English summary
A small AI-assisted Python learning project to parse CSV, validate input, calculate illustrative product margins and rank products. It includes three unit tests and a reproducible synthetic demo. Run the above commands without additional dependencies.

**Mohamed Baslam** · Formación en Python, IA y automatización.
