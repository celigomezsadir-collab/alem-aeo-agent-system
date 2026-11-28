
# Validación funcional — Alem AEO Agent System

## 1. Objetivo

Validar el funcionamiento de la arquitectura multiagente,
la toma de decisiones, la integración con herramientas
externas y la intervención humana.

Las pruebas corresponden a una Proof of Concept y no
constituyen una evaluación estadística de rendimiento.

## 2. Matriz de pruebas

| Caso | Escenario | Resultado observado | Agentes |
|---|---|---|---:|
| POC-001 | Inconsistencia entre producto y fuente | REVISION_HUMANA | 2 |
| POC-002 V1 | Ficha deficiente recuperable | PENDIENTE_APROBACION | 3 |
| POC-002 V2 | Optimización con instrucciones mejoradas | PENDIENTE_APROBACION | 3 |
| POC-003 | Identidad ambigua y evidencia insuficiente | REVISION_HUMANA | 2 |
| POC-004 | Ficha optimizada simulada | CONSERVAR | 1 |

## 3. Caso POC-001

Producto: Eukanuba Gato Cachorro.

El sistema identificó oportunidades de mejora y derivó
el producto a investigación.

La fuente proporcionada no correspondía al producto,
por lo que el sistema finalizó en REVISION_HUMANA.

Resultado: bloqueo de la optimización ante inconsistencias.

Evidencias: ../evidence/POC-001/

## 4. Caso POC-002

Producto: Eukanuba Perro Adulto Raza Grande x15Kg.

El sistema identificó una ficha deficiente, investigó
información del fabricante y generó una propuesta
de optimización.

### Primera versión

Se detectaron oportunidades de mejora relacionadas con:

- Afirmaciones comerciales no verificadas.
- Omisión de información relevante.
- Estructura semántica.
- Trazabilidad de afirmaciones.

La revisión humana determinó REQUIERE_AJUSTES.

### Segunda versión

Se reforzaron las instrucciones de investigación y
optimización, priorizando información verificable,
estructura semántica y ausencia de afirmaciones
comerciales no autorizadas.

La propuesta fue reprocesada correctamente.

La aprobación final fue simulada para validar el
funcionamiento del mecanismo Human in the Loop.

No constituye autorización comercial de publicación.

Evidencias:

- ../evidence/POC-002_integrado/
- ../evidence/POC-002_V2/

## 5. Caso POC-003

Producto: Royal Canin Exigent.

La información disponible no permitía identificar
inequívocamente la variante del producto.

El agente investigador determinó que la evidencia
era insuficiente y recomendó revisión humana.

El agente optimizador no fue ejecutado.

Resultado: REVISION_HUMANA.

Evidencias: ../evidence/POC-003/

## 6. Caso POC-004

Caso positivo controlado, construido a partir de una
propuesta previamente optimizada.

No corresponde a una ficha independiente publicada
en el ecommerce.

Durante la primera ejecución se identificó una
inconsistencia en el nombre de un campo JSON.

Se implementó una normalización del campo y se
realizó una nueva ejecución.

Resultado final: CONSERVAR.

Únicamente se ejecutó el agente auditor.

Evidencias: ../evidence/POC-004/

## 7. Evaluación cualitativa de la iteración

| Indicador | V1 | V2 |
|---|---:|---:|
| Criterios plenamente cumplidos | 4/10 | 8/10 |
| Cumplimiento | 40% | 80% |

La diferencia observada fue de 40 puntos porcentuales.

La comparación corresponde a una evaluación cualitativa
interna de dos propuestas para un mismo producto.

No demuestra causalidad, rendimiento general del sistema
ni incremento de posicionamiento AEO.

Persisten oportunidades de mejora en trazabilidad y
validación factual.

## 8. Validación del Human in the Loop

Se comprobó el funcionamiento de:

- Registro de una solicitud humana de ajustes.
- Sincronización de la decisión con el catálogo.
- Reprocesamiento autorizado manualmente.
- Registro de una aprobación humana simulada.
- Actualización del estado a APROBADO.
- Ausencia de publicación automática.

## 9. Estado final de los casos

| Caso | Estado final |
|---|---|
| POC-001 | REVISION_HUMANA |
| POC-002 | APROBADO |
| POC-003 | REVISION_HUMANA |
| POC-004 | CONSERVAR |

## 10. Evidencias visuales

Las capturas seleccionadas se encuentran en:

../evidence/screenshots/

Incluyen registros de ejecución, resultados de auditoría,
investigación, optimización y revisión humana.

## 11. Conclusiones

Las pruebas permitieron validar los tres recorridos
principales del sistema:

1. Conservación de fichas optimizadas.
2. Derivación a revisión humana ante información insuficiente.
3. Generación de propuestas de optimización con aprobación
   humana posterior.

También se validó la capacidad de registrar excepciones
y realizar iteraciones sobre las instrucciones de los agentes.

La POC demuestra viabilidad funcional, pero todavía requiere
validaciones adicionales antes de una implementación
productiva a escala.

No se han medido incrementos reales de tráfico, visibilidad
AEO, conversión ni ahorro operativo.
