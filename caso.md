# Vitalis — Una historia de señales tempranas, dudas razonables y decisiones que no son solo del algoritmo

Caso narrativo extendido con dinámicas organizacionales y decisiones basadas en datos

*Caso D del curso · Sector: salud / gestión hospitalaria, priorización de seguimiento post-alta*

> **Exhibits de este caso:** las cifras del Acto II y del plan analítico
> están extraídas directamente de
> `datasets-sinteticos/readmision-hospitalaria/readmision_hospitalaria.csv`
> y documentadas en `exhibits/01-tablero-comite-medico.md`,
> `exhibits/02-sesgo-socioeconomico-mediado.md` y
> `exhibits/03-correlacion-variables-clinicas.md`.

---

## Acto I — El origen: una promesa

El Dr. Ricardo Amaya dirigió durante catorce años el servicio de
medicina interna de Vitalis antes de asumir como Director Médico de la
red completa, justo cuando la ocupación de camas empezó a ser el tema
recurrente de cada junta directiva. La Dra. Lucía Ferreira, bioestadística
que había trabajado en vigilancia epidemiológica, se convirtió en su
contraparte técnica al liderar la nueva Dirección de Analítica en
Salud. Vitalis se propuso en 2022 una promesa deliberadamente modesta:
*«No reemplazamos el juicio clínico. Anticipamos qué pacientes necesitan
más atención después del alta, para que nadie salga de aquí sin un plan
real de seguimiento»*.

En el primer año, un tablero simple de factores de riesgo ayudó a
priorizar llamadas de seguimiento cuando había tiempo de sobra. En el
segundo año, con la red completa operando cerca del 95% de ocupación de
camas de forma sostenida, la pregunta cambió de "a quién llamamos
primero" a "a quién damos de alta primero, con la confianza de que no
va a volver en 30 días". Esa pregunta ya no era solo clínica — era
también una pregunta de capacidad operativa, y el comité médico no
estaba dispuesto a que un algoritmo la respondiera solo.

### Escena 1 — El correo que detona el trimestre

**Asunto: «Comité médico extraordinario — ocupación al 97% y una
readmisión evitable: ¿fallo del protocolo o falta de camas?»**

El correo lo envió el Dr. Simón Uribe, presidente del Comité de Ética y
Riesgo Clínico, después de que un paciente de 78 años, dado de alta sin
cita de seguimiento programada por la presión de liberar camas,
reingresara a los 12 días con una complicación que un seguimiento a
tiempo probablemente habría detectado antes. Marcela Trujillo, Gerente
de Operaciones, había estado pidiendo desde hacía semanas una forma más
rápida de decidir a quién dar de alta con seguridad. El Dr. Amaya
convocó a la Dra. Ferreira esa misma tarde. «Necesitamos algo que ayude
a priorizar el seguimiento sin que se nos escape otro caso como este».
Lucía fue cautelosa: «El tablero actual usa reglas simples que no
capturan bien cómo interactúan las comorbilidades con la falta de
seguimiento ambulatorio. Puedo mejorar la priorización, pero necesito
que quede claro, desde ahora, que esto ayuda a decidir — no decide
solo».

## Acto II — El tablero político: métricas, egos y realidades

Sala de comité, miércoles 8:00 a.m. El Dr. Amaya a la cabeza. A un
lado, el equipo clínico y Marcela (Operaciones); al otro, la Dra.
Ferreira y su equipo de datos; al fondo, el Dr. Uribe (Ética/Riesgo
Clínico) y la Oficial de Cumplimiento Legal de la red.

El tablero —reproducido en `exhibits/01-tablero-comite-medico.md`—
mostraba: tasa de readmisión a 30 días global en 19.35%; una brecha por
edad de 14.5% (menores de 40) a 25.2% (mayores de 75); una diferencia
menor pero real por género (18.7% en mujeres, 20.0% en hombres);
duración promedio de hospitalización de casi 4 días — el número que
Marcela repetía como argumento de presión de camas.

— «Necesitamos decidir más rápido a quién dar de alta con confianza»,
dijo Marcela. — «Y yo necesito que "más rápido" no signifique
"automático sin que un médico lo revise"», respondió el Dr. Uribe. La
Dra. Ferreira añadió: «El modelo puede priorizar mejor que las reglas
actuales, pero antes de hablar de automatizar cualquier cosa, tenemos
que auditar si esa priorización trata igual a un paciente de 35 años
que a uno de 80, y a una mujer igual que a un hombre — la disparidad
por edad ya es real en los datos crudos, antes de que exista modelo
alguno». El Dr. Amaya zanjó: «Decisión la próxima semana. Y ningún
paciente sale de aquí porque un número lo dijo, sin que un médico lo
haya visto primero — al menos hasta que sepamos exactamente cuánto
podemos confiar en ese número».

### Alternativas (y por qué generan dudas razonables)

En salud no hablamos de "competidores" en sentido comercial, sino de
alternativas que compiten por la confianza del comité médico y de los
pacientes:

**MedInsight** — plataforma certificada de otro proveedor, ya validada
en dos redes hospitalarias de la región. Genera dudas porque migrar
tiene costo de adopción, pero ya acumula historial de aprobación
regulatoria que la herramienta propia de Vitalis todavía no tiene.

**El criterio clínico tradicional, sin apoyo de modelos** — la
alternativa por defecto si el comité de ética no queda convencido.
Genera dudas razonables porque, aunque más lento y más variable entre
médicos, no introduce el riesgo de que una priorización automatizada
esté sistemáticamente sesgada sin que nadie lo note a tiempo.

**ClinIQ** — startup con un proceso de aprobación regulatoria más ágil
que el de Vitalis, aunque con menos tiempo de validación clínica en
campo. Genera dudas porque presiona a acelerar el despliegue propio sin
necesariamente tener la misma evidencia de seguridad y equidad.

Vitalis no podía competir por velocidad de aprobación regulatoria, pero
sí por **validación clínica rigurosa y auditoría de equidad explícita**
— algo que ni MedInsight ni ClinIQ mostraban con el mismo nivel de
detalle en sus materiales públicos.

## Acto III — Dos caminos, dos roles (el estudiante decide)

Este caso te invita a vivir la historia desde dos perspectivas
simultáneas que chocan y se complementan.

**Rol A — Director Médico (Dr. Amaya):** debes responder a la presión
de ocupación de camas sin repetir un caso como el del paciente de 78
años, sostener la confianza del comité médico y del comité de ética, y
decidir qué tanto delegar en un sistema automatizado de priorización de
seguimiento post-alta.

**Rol B — Directora de Analítica en Salud (Dra. Ferreira):** debes
construir, en dos sprints, evidencia de que el nuevo sistema de
priorización mejora la detección de riesgo real, auditar
explícitamente la disparidad por edad y género (Exhibit 1) además de la
disparidad socioeconómica mediada por el seguimiento ambulatorio
(Exhibit 2), y diseñar el nivel de automatización de forma que el
comité de ética pueda aprobarlo sin reservas.

### La fricción sana (y necesaria) entre Dirección Médica y Analítica

Marcela (Operaciones) quiere una decisión de alta más rápida, ya, para
aliviar la presión de camas. El Dr. Uribe (Ética/Riesgo Clínico) pesa
en esta fricción tanto como el propio Dr. Amaya: ninguna automatización
de una decisión clínica se despliega sin su aprobación explícita, y su
pregunta central es sobre responsabilidad legal — si un modelo prioriza
mal a un paciente y eso deriva en un desenlace adverso, ¿quién responde?
La Oficial de Cumplimiento Legal exige que cualquier nivel de
automatización quede documentado como una decisión asistida, nunca como
una decisión exclusivamente algorítmica, mientras la normativa vigente
lo exija. La Dra. Ferreira quiere que la auditoría de equidad sea
condición de aprobación, no un anexo posterior. La junta directiva
quiere una frase simple: *«¿Esto libera camas de forma segura, o solo
las libera más rápido?»*

## Acto IV — El historial clínico también tiene memoria: contexto y sesgo

El comité médico, como suele pasar, preguntó primero por lo obvio:
¿el modelo discrimina por edad o por género? La respuesta, con
evidencia (Exhibit 1), fue matizada. La brecha por **edad** es real y
clínicamente esperable —de 14.5% en menores de 40 a 25.2% en mayores de
75— pero es precisamente el tipo de variable que, usada sin cuidado
para *priorizar* recursos limitados de seguimiento, puede convertirse
en una política que sistemáticamente relega a los pacientes más
jóvenes, incluso cuando su riesgo individual lo justifica. La brecha
por **género**, en cambio, es pequeña (18.7% vs. 20.0%) — una buena
noticia, pero no una razón para dejar de auditarla, porque un modelo
puede introducir disparidad de género por variables correlacionadas
aunque la diferencia base sea mínima.

Lo que el comité no preguntó al principio, y que el Exhibit 2 obligó a
poner sobre la mesa, fue una disparidad mayor que la de edad: un
paciente de nivel socioeconómico bajo tiene menos de la mitad de
probabilidad de salir con seguimiento ambulatorio programado que uno de
nivel alto (35.8% vs. 81.1%) — no por severidad clínica distinta, sino
por acceso desigual al sistema de salud ambulatorio. Y esa variable,
`tiene_seguimiento_ambulatorio_programado`, es de las más predictivas
del propio riesgo de readmisión (Exhibit 3) — lo que significa que
excluir `nivel_socioeconomico` del modelo, por sí solo, no elimina la
disparidad: solo la esconde detrás de una variable que sigue estando
ahí, con buena razón clínica para quedarse.

«Prioricemos con los datos, sí», dijo el Dr. Amaya en el cierre del
Acto II, ya solo con Lucía en la sala, «pero si el sistema aprende que
un paciente de nivel bajo históricamente no recibe seguimiento y por
eso lo prioriza distinto, no estamos corrigiendo el problema — lo
estamos automatizando con más precisión».

## Acto V — Tres estrategias y sus consecuencias internas

El memo de alternativas, con copia al Dr. Uribe para su revisión ética,
llegó el jueves. Elegir no era solo un ejercicio técnico: tocaba la
responsabilidad legal de cada decisión de alta, la carga operativa del
equipo de seguimiento, y qué tan rápido realmente se podían liberar
camas sin repetir el incidente que detonó el caso.

**A) Modelo como sugerencia informativa, sin acción automática**
El sistema genera un score de riesgo y los factores principales
(Exhibit 3), visible para el equipo clínico, pero **ninguna decisión de
alta o de priorización de seguimiento se activa sin que un médico la
revise y la apruebe**.
*Entrega:* score de riesgo + top factores, integrado al resumen de
alta que ya revisa el equipo tratante.
*Implicación organizacional:* adopción más fácil ante el comité de
ética (ninguna decisión clínica se delega); impacto limitado en la
velocidad real de alta, porque el cuello de botella —tiempo del médico
para revisar cada caso— no cambia.

**B) Automatización completa de la priorización de seguimiento
post-alta**
El sistema asigna automáticamente el nivel de seguimiento
post-alta (frecuencia de llamadas, urgencia de la cita ambulatoria) sin
revisión médica caso por caso.
*Entrega:* la mayor ganancia de velocidad operativa de las tres
opciones — libera tiempo clínico casi por completo de esta decisión.
*Implicación organizacional:* el Comité de Ética y Legal difícilmente
la aprueban sin un historial de validación mucho más largo del que
Vitalis tiene hoy; expone a la red a responsabilidad legal directa si
la priorización automática falla en un caso de alto riesgo real —
exactamente el escenario que detonó el Acto I.

**C) Human-in-the-loop con umbral de confianza**
El sistema actúa de forma automática (agenda la cita de seguimiento,
activa el protocolo de llamada) solo en los casos donde su confianza
está por encima de un umbral validado; por debajo del umbral, el caso
se enruta a revisión médica obligatoria antes de cualquier acción.
*Entrega:* velocidad operativa en los casos claros, sin ceder el
control clínico en los casos ambiguos — que son, frecuentemente, los de
mayor riesgo real.
*Implicación organizacional:* exige definir y validar ese umbral con
evidencia (no de forma arbitraria), y un proceso claro de qué pasa con
los casos que quedan bajo revisión médica cuando la ocupación de camas
ya está al límite — mayor complejidad de diseño que las otras dos
opciones, pero es la única que el Dr. Uribe consideró aprobable en la
primera revisión.

## Dinámicas organizacionales: roles, incentivos y RACI

El boceto acordado para el piloto de 90 días en la unidad de mayor
presión de camas:

| Rol | Dueño de qué |
|---|---|
| Dr. Amaya — Director Médico | Dueño del resultado clínico: seguridad del protocolo de alta y confianza del equipo tratante. |
| Dra. Ferreira — Directora de Analítica en Salud | Dueña del método: validación, auditoría de equidad, definición del umbral de confianza. |
| Marcela — Gerente de Operaciones | Dueña de la eficiencia operativa: tiempo de alta y ocupación de camas. |
| Dr. Uribe — Comité de Ética y Riesgo Clínico | Dueño de la aprobación del nivel de automatización y del criterio de equidad aceptable. |
| Oficial de Cumplimiento Legal | Dueña de la documentación de responsabilidad y del cumplimiento normativo sobre decisiones asistidas por algoritmo. |

**RACI del piloto (resumen):**

| Actividad | Responsable (R) | Aprobador (A) | Consultado (C) | Informado (I) |
|---|---|---|---|---|
| Recomendar estrategia A/B/C | Dra. Ferreira (Datos) | Comité de Ética | Dr. Amaya, Marcela | Legal |
| Definir umbral de confianza para automatización parcial | Dra. Ferreira + Dr. Amaya | Comité de Ética | Legal | Marcela |
| Auditoría de equidad (edad, género, y proxy socioeconómico) | Dra. Ferreira | Comité de Ética | Dr. Amaya | Legal |
| Monitoreo y reentreno | Dra. Ferreira | Dr. Amaya | Comité de Ética | Marcela |

A diferencia de un caso de retail o manufactura, aquí el Comité de
Ética y Riesgo Clínico es **Aprobador**, no solo Consultado, en
prácticamente toda decisión que toque el nivel de automatización de una
decisión clínica.

## Cultura: seguridad psicológica y comité de calidad sin señalamientos

El Dr. Amaya distinguió, desde el incidente que detonó el caso, dos
principios que no se mezclan: *(1) «El caso del paciente de 78 años se
revisa para entender qué falló en el protocolo, sin señalar a quien
tomó la decisión bajo presión de camas» — pero (2) «la seguridad del
paciente nunca es negociable, y eso no es una regla de aprendizaje
organizacional, es una línea que no se cruza»*. El ritual central es la
**revisión mensual del comité de ética y calidad**, con presencia
clínica obligatoria, donde se revisan tanto los casos de alto riesgo
mal priorizados como la auditoría de equidad del sistema por edad,
género y el mecanismo socioeconómico mediado.

## Microescenas: correos, chats y notas internas

— **Nota del Comité de Ética (Dr. Uribe):** «Antes de aprobar cualquier
automatización, necesito ver la tasa de falsos negativos por banda de
edad, no solo el promedio general. Un modelo que falla más en pacientes
jóvenes de alto riesgo real es tan peligroso como uno que falla más en
adultos mayores».

— **Chat de una enfermera de seguimiento:** «La lista de priorización
de esta semana tiene más pacientes con seguro privado que las semanas
anteriores. Antes llamábamos primero a quien parecía más grave; ahora
no sé si estamos llamando a quien más lo necesita».

— **Correo de la Oficial de Cumplimiento Legal:** «Cualquier nivel de
automatización tiene que quedar documentado como decisión asistida por
un profesional de la salud. Si un caso prioritario queda solo en manos
del sistema, necesitamos poder mostrar, caso por caso, por qué ese
nivel de confianza fue suficiente para no requerir revisión humana».

— **Nota de Marcela (Operaciones):** «Con la ocupación al 97%, cada
hora que un médico dedica a revisar manualmente un caso de riesgo bajo
es una hora que no dedica a un caso complejo. Necesito que el sistema
filtre los casos obvios, no que revise todos por igual».

## Plan analítico técnico (rol de Analítica en Salud): dos sprints

**Sprint 1 (2 semanas): baseline explicable + auditoría de edad y
género**
- *EDA:* tasa de `readmision_30_dias` por banda de `edad` y por
  `genero` (Exhibit 1); ranking de variables clínicas asociadas al
  target (Exhibit 3).
- *Features:* comorbilidades (`diabetes`, `enfermedad_renal_cronica`,
  `enfermedad_cardiaca`), `num_hospitalizaciones_previas_12m`,
  `num_visitas_urgencias_12m`, `tiene_seguimiento_ambulatorio_programado`;
  excluir `nivel_socioeconomico` y `seguro_medico` como features
  directas de entrada.
- *Modelo:* regresión logística como baseline, con top-3 factores
  clínicos por predicción (Estrategia A).
- *Auditoría obligatoria (no opcional):* sensibilidad y especificidad
  del modelo desagregadas por banda de edad y por género — el comité
  de ética exigió explícitamente esta tabla antes de cualquier
  aprobación.
- *Entrega:* reporte para el comité médico con factores de riesgo +
  auditoría de desempeño por edad y género.

**Sprint 2 (3 semanas): umbral de confianza y auditoría del mecanismo
socioeconómico**
- *Modelo:* gradient boosting sobre el conjunto completo de variables
  clínicas (excluyendo variables sensibles directas), con calibración
  de probabilidad para poder fijar un umbral de confianza defendible
  (Estrategia C).
- *Auditoría de equidad extendida:* verificar si, aun excluyendo
  `nivel_socioeconomico` y `seguro_medico`, el modelo reproduce la
  disparidad observada en el Exhibit 2 a través de
  `tiene_seguimiento_ambulatorio_programado` y variables de utilización
  de servicios.
- *Política anti-leakage:* ninguna variable registrada después del
  alta (resultado de la readmisión misma) puede usarse como feature de
  entrada.
- *Definición del umbral de confianza:* fijar, con evidencia, el nivel
  de probabilidad por encima del cual el sistema puede actuar sin
  revisión médica (Estrategia C), y estimar qué proporción de los casos
  de esta unidad calificarían para esa vía automática.
- *Entrega:* tablero técnico (sensibilidad/especificidad por edad y
  género, cobertura del umbral de confianza) + protocolo de
  intervención clínica asociado a cada nivel de riesgo, listo para la
  revisión del Comité de Ética.

## Tu decisión (doble): negocio y técnica

**Como Director Médico:** elige la estrategia A/B/C, define el
protocolo de revisión médica obligatoria para los casos que queden bajo
el umbral de confianza, y redacta el mensaje que el comité de ética
presenta a la junta directiva explicando el cambio y su evidencia de
equidad.

**Como Directora de Analítica en Salud:** selecciona el modelo baseline
frente al avanzado según la evidencia del Sprint 1, fija el umbral de
confianza que separa la vía automática de la vía de revisión médica
obligatoria, y define la política de reentrenamiento y de reauditoría
de equidad por edad, género y el mecanismo socioeconómico.

## Epílogo — dos futuros probables

**A) Convergencia:** la estrategia C (human-in-the-loop con umbral de
confianza) libera tiempo clínico en los casos de riesgo bajo claro,
sin ampliar la brecha por edad ni por el mecanismo socioeconómico
mediado; el Comité de Ética aprueba la extensión del piloto a las
demás unidades citando la auditoría de equidad como el estándar que
esperaban ver desde el principio; la ocupación de camas mejora sin que
se repita un caso como el del Acto I.

**B) Disonancia:** el modelo de la Estrategia C muestra un desempeño
técnico sólido en las pruebas de la Dra. Ferreira — pero el Comité de
Ética exige un periodo de validación adicional antes de aprobar
cualquier acción automática, porque la auditoría muestra que el umbral
de confianza propuesto todavía deja pasar, sin revisión, una proporción
de casos de pacientes mayores de 75 años que el comité considera
inaceptable. Se mantiene la Estrategia A en producción mientras se
ajusta el umbral, y se redefine el RACI para que la auditoría de
equidad por edad, género y nivel socioeconómico forme parte del diseño
desde el Sprint 1 de cualquier iteración futura, no de una revisión
posterior.

## Material para clase (trabajo en equipo)

**Equipo 1 (Dirección Médica):** redacta el comunicado que el Dr. Amaya
presenta a la junta directiva justificando la estrategia elegida y el
protocolo de revisión médica asociado.

**Equipo 2 (Analítica en Salud):** presenta el EDA de la disparidad por
edad y género (Exhibit 1), el baseline y la auditoría de equidad
extendida al mecanismo socioeconómico (Exhibit 2).

**Equipo 3 (Operaciones/Camas):** construye la sensibilidad de
ocupación de camas y tiempo clínico liberado frente a distintos
umbrales de confianza para la vía automática.

**Equipo 4 (Comité de Ética/Cumplimiento Legal):** evalúa el riesgo de
sesgo por edad, género y variables proxy, y redacta el criterio de
equidad y responsabilidad legal para aprobar cada nivel de
automatización.

## Guía de evaluación

1. Coherencia entre la decisión clínica (estrategia elegida, protocolo
   de revisión) y la evidencia técnica que la respalda, citando los
   exhibits correspondientes.
2. Manejo del riesgo (sesgo por edad, género y variables proxy
   socioeconómicas, leakage) y claridad de la auditoría de equidad
   presentada al comité.
3. Diseño del piloto: métricas clínicas, umbral de confianza
   defendible, y protocolo explícito de reauditoría antes de escalar.
4. Narrativa: ¿puede un profesional clínico confiar y actuar sobre esta
   señal sin que sustituya su propio juicio?
