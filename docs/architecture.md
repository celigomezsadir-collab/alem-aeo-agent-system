
# Arquitectura — Alem AEO Agent System

## 1. Arquitectura general

El sistema utiliza una arquitectura multiagente con ejecución
secuencial condicionada, desarrollada mediante CrewAI y
orquestada mediante Python.

Cada agente tiene responsabilidades específicas y utiliza los
resultados de las etapas anteriores para tomar decisiones.

## 2. Componentes del sistema

| Componente | Responsabilidad |
|---|---|
| Google Sheets | Entrada de datos, almacenamiento y revisión |
| run_automation.py | Disparador y orquestación |
| flow.py | Construcción de agentes y validación de resultados |
| crew.jsonc | Configuración de tareas |
| agents/ | Roles, objetivos e instrucciones de los agentes |
| ScrapeWebsiteTool | Extracción de información web |
| Gemini | Procesamiento mediante inteligencia artificial |
| review.py | Sincronización de decisiones humanas |

## 3. Diagrama de arquitectura

```mermaid
flowchart TD
    A["Google Sheets: catálogo"] --> B["Trigger manual"]
    B --> C["AEO Auditor"]
    C --> D{"¿Requiere investigación?"}
    D -->|No| E["CONSERVAR"]
    D -->|Sí| F["Product Researcher"]
    G["Fuente oficial"] --> F
    F --> H{"¿Evidencia suficiente?"}
    H -->|No| I["REVISION_HUMANA"]
    H -->|Sí| J["Content Optimizer"]
    J --> K{"¿Contenido generado?"}
    K -->|Bloqueado| X["BLOQUEADO"]
    K -->|Sí| L["PENDIENTE_APROBACION"]
    L --> M["Revisión humana"]
    M --> N["review.py"]
    N --> O{"Decisión"}
    O --> P["APROBADO"]
    O --> Q["REQUIERE_AJUSTES"]
    O --> R["RECHAZADO"]
    Q -->|Reprocesamiento manual| B
    C -.-> S["Registro de auditoría"]
    F -.-> T["Registro de investigación"]
    J -.-> U["Registro de optimización"]
```

## 4. Colaboración entre agentes

### AEO Auditor

Recibe los datos originales del producto y realiza una
evaluación mediante una rúbrica interna de 100 puntos.

Determina si corresponde conservar la ficha o iniciar
una investigación.

### Product Researcher

Recibe los datos originales y el resultado de auditoría.

Consulta la fuente oficial proporcionada y determina si
la identidad y la información disponible permiten continuar.

### Content Optimizer

Recibe los datos originales, la auditoría y los resultados
de investigación.

Genera una propuesta de contenido SEO y AEO utilizando
la información identificada como verificada.

## 5. Lógica de decisión

La inteligencia artificial genera recomendaciones que son
evaluadas mediante reglas implementadas en Python.

El sistema comprueba:

- Identidad del producto.
- Existencia de una URL oficial proporcionada.
- Disponibilidad de fuentes consultadas.
- Suficiencia de información.
- Ausencia de contradicciones declaradas.
- Validez de las decisiones generadas.

Si estas condiciones no se cumplen, el producto se deriva
a revisión humana sin ejecutar el agente optimizador.

Estas comprobaciones no garantizan por sí mismas la
exactitud factual de las afirmaciones generadas.

## 6. Herramientas e integraciones

El sistema integra dos capacidades externas principales:

- ScrapeWebsiteTool para extracción de información web.
- Google Sheets API mediante gspread para lectura y
  escritura de información.

Gemini funciona como modelo de lenguaje de los tres agentes.

## 7. Human in the Loop

La revisión humana constituye una instancia obligatoria
para las propuestas de contenido.

El responsable puede aprobar, rechazar o solicitar ajustes.

El módulo review.py valida los campos de revisión y
sincroniza el estado correspondiente con el catálogo.

No existe publicación automática en Tiendanube.

## 8. Trazabilidad

Cada ejecución genera un Run ID único.

Este identificador permite relacionar los registros de
auditoría, investigación, optimización y revisión.

Los resultados se almacenan en Google Sheets y mediante
archivos JSON locales.

## 9. Seguridad y limitaciones

- Las credenciales se almacenan localmente.
- No se incorpora el catálogo empresarial completo.
- El procesamiento se realiza individualmente.
- El disparador es manual.
- Las fuentes oficiales se proporcionan previamente.
- La validación factual requiere supervisión humana.
- No existe autenticación individual del revisor en el código.
- No se contempla ejecución concurrente.
- No existe integración de publicación automática.
