# Exhibit 2 — La disparidad que edad y género no muestran (Acto IV)

Fuente: `readmision_hospitalaria.csv`. El comité médico suele preguntar
primero por edad y género cuando se discute sesgo algorítmico en salud
(Exhibit 1). Esta tabla muestra que, en este dataset, **la disparidad
más fuerte está en otro lado**.

## Readmisión por nivel socioeconómico

| `nivel_socioeconomico` | Tasa de readmisión | N |
|---|---:|---:|
| `alto` | 14.1% | 1,216 |
| `medio` | 18.0% | 2,685 |
| **`bajo`** | **24.2%** | 2,099 |

Brecha de **10.1 puntos** entre `alto` y `bajo` — mayor que la brecha
completa de edad (10.7 puntos entre menores de 40 y mayores de 75, pero
comparando los extremos de una variable con 4 bandas, no 3).

## Readmisión por tipo de seguro médico

| `seguro_medico` | Tasa de readmisión | N |
|---|---:|---:|
| `privado` | 16.4% | 2,465 |
| `publico` | 19.3% | 2,475 |
| **`sin_seguro`** | **26.4%** | 1,060 |

## El mecanismo: seguimiento ambulatorio programado al alta

| Grupo | % con `tiene_seguimiento_ambulatorio_programado` |
|---|---:|
| Nivel socioeconómico `alto` | 81.1% |
| Nivel socioeconómico `medio` | 61.3% |
| **Nivel socioeconómico `bajo`** | **35.8%** |
| Seguro `privado` | 70.4% |
| Seguro `público` | 54.5% |
| **Sin seguro** | **28.1%** |

## Lectura para el caso

- Un paciente de nivel socioeconómico `bajo` tiene **menos de la
  mitad** de probabilidad de salir del hospital con una cita de
  seguimiento programada que uno de nivel `alto` — no porque su
  severidad clínica sea distinta, sino porque el acceso al sistema de
  salud ambulatorio es distinto.
- Esta es la disparidad que **de verdad** explica buena parte de la
  brecha de readmisión — más que edad o género — y es la que un comité
  enfocado solo en "¿el modelo discrimina por edad o género?" corre el
  riesgo de no ver.
- Si el modelo excluye `nivel_socioeconomico` y `seguro_medico` como
  variables sensibles (buena práctica), pero conserva
  `tiene_seguimiento_ambulatorio_programado`, `num_visitas_urgencias_12m`
  y `num_hospitalizaciones_previas_12m` como features (que sí debería
  conservar, son predictores clínicos legítimos), **el sesgo puede
  colarse de todas formas** por la vía de estas variables proxy — la
  pregunta correcta no es "¿excluimos la variable sensible?", es
  "¿qué hacemos con la disparidad que persiste incluso después de
  excluirla?"
