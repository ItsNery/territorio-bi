# Exploración inicial de datos

## Fuentes y alcance

- DENUE Tlaxcala, edición noviembre de 2026 según los metadatos incluidos: 99,527 establecimientos. Se filtran los códigos 464111 y 464112.
- ITER, Censo de Población y Vivienda 2020, Tlaxcala: 1,323 filas. La población corresponde a 2020; no es contemporánea al DENUE.

## Resultados iniciales

- Hay 1,214 farmacias: 1,073 sin minisúper y 141 con minisúper. El ID no presenta duplicados; los campos esenciales de clave geográfica y coordenadas no están vacíos.
- El ITER contiene 1,175 filas de localidades individuales al excluir totales estatal y municipales y los agregados 9998 y 9999. Sus claves entidad-municipio-localidad no se repiten y POBTOT es numérico en estas filas.
- Al relacionar las fuentes por claves geográficas, 1,208 farmacias tienen correspondencia y 6 no: municipio 041, localidad 0002, Panzacola. Es necesario investigar el cambio o discrepancia antes de asignarlas a otra localidad.

## Decisiones y límites

Las claves geográficas se conservan como texto para mantener los ceros iniciales. No se suman totales y localidades porque se duplicaría la población; tampoco se tratan los agregados 9998 y 9999 como localidades individuales. La ausencia de registros en DENUE no demuestra ausencia real de servicios. La relación por localidad no mide distancias ni permite inferir rentabilidad. Las coordenadas se verificaron en rangos geográficos globales, no contra los límites de Tlaxcala. La codificación de caracteres del DENUE requiere revisión antes de usar sus nombres para presentación.

Ejecuta `python src/eda_inicial.py` para reproducir los conteos. Próximo paso: revisar los diccionarios y la discrepancia geográfica, y definir controles de calidad y tratamiento antes de construir indicadores.
