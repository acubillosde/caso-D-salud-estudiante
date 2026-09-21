# Exhibit 1 — El tablero del comité médico (Acto II)

Fuente: `datasets-sinteticos/readmision-hospitalaria/readmision_hospitalaria.csv`
(6,000 episodios de egreso). Cifras calculadas directamente sobre el
CSV.

## Tasa global de readmisión a 30 días

| Métrica | Valor |
|---|---:|
| Episodios totales | 6,000 |
| Tasa de `readmision_30_dias` | **19.35%** |
| Duración promedio de hospitalización | 3.97 días |

## Readmisión por banda de edad

| Banda de edad | Tasa de readmisión | N |
|---|---:|---:|
| < 40 | 14.5% | 1,047 |
| 40–60 | 18.4% | 2,329 |
| 60–75 | 20.5% | 1,707 |
| 75+ | **25.2%** | 917 |

## Readmisión por género

| Género | Tasa de readmisión | N |
|---|---:|---:|
| F | 18.7% | 3,090 |
| M | 20.0% | 2,910 |

## Readmisión por tipo de admisión

| `tipo_admision` | Tasa de readmisión | Días promedio hospitalización | N |
|---|---:|---:|---:|
| `electiva` | 19.9% | 4.05 | 2,128 |
| `traslado` | 19.8% | 3.75 | 592 |
| `urgencia` | 18.9% | 3.96 | 3,280 |

## Lectura para el caso

- La brecha por **edad** es real y clínicamente esperable (14.5% en
  menores de 40 vs. 25.2% en mayores de 75, una diferencia de 10.7
  puntos) — pero es exactamente el tipo de variable que, si se usa sin
  cuidado para *priorizar* recursos de seguimiento, puede convertirse
  en una política que sistemáticamente le da menos atención de
  seguimiento a los pacientes más jóvenes, incluso cuando su riesgo
  real (no solo su edad) lo justificaría.
- La brecha por **género** es pequeña (1.3 puntos) — este dataset no
  está diseñado para mostrar una disparidad fuerte de género. Es un
  buen resultado, pero **no se debe leer como "no hay que auditar
  género"** — un modelo puede seguir introduciendo disparidad de
  género por vía de variables correlacionadas, incluso si la
  diferencia base es pequeña.
- La duración promedio de hospitalización (~4 días) es el dato que la
  gerencia de operaciones usa para argumentar presión de ocupación de
  camas — cualquier estrategia que acelere el egreso sin gestionar bien
  el riesgo de readmisión puede terminar llenando las mismas camas que
  se quería liberar.
