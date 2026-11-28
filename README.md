
# Alem AEO Agent System

### Inteligencia artificial aplicada a Growth Marketing, Ecommerce y Answer Engine Optimization

**Versión:** 1.0.0  
**Autora:** Celina Gómez Sadir  
**Proyecto:** Growth Marketing — Veterinaria Alem  
**Estado:** Proof of Concept (POC) funcional

![Python](https://img.shields.io/badge/Python-3.12-blue)
![CrewAI](https://img.shields.io/badge/CrewAI-Multiagent-orange)
![Gemini](https://img.shields.io/badge/Google-Gemini-blue)
![Google Sheets](https://img.shields.io/badge/Google-Sheets-green)
![Status](https://img.shields.io/badge/Status-Functional_POC-success)

---

## 1. Descripción del proyecto

Alem AEO Agent System es un sistema multiagente de inteligencia artificial diseñado para automatizar la auditoría, investigación y optimización de fichas de productos de ecommerce, aplicando principios de Search Engine Optimization (SEO) y Answer Engine Optimization (AEO).

El proyecto surge a partir de una problemática real de Veterinaria Alem: la dificultad de mantener actualizado y optimizado un catálogo digital de más de 1.100 productos con recursos operativos limitados.

La solución combina agentes especializados, investigación de fuentes oficiales, procesamiento condicional mediante Python e integración con Google Sheets, incorporando supervisión humana antes de cualquier eventual publicación comercial.

El sistema no publica contenido automáticamente en Tiendanube.

## 2. Contexto y oportunidad de negocio

La auditoría inicial del catálogo identificó oportunidades relacionadas con la calidad, profundidad y estructuración de la información disponible en las fichas de productos.

| Indicador | Resultado |
|---|---:|
| Productos únicos analizados | 1.176 |
| Productos visibles | 1.112 |
| Productos sin descripción | 35 |
| Productos con descripciones de 1 a 29 palabras | 616 |
| Productos sin descripción o con descripción breve | 651 |
| Proporción de fichas prioritarias según extensión | 55,4% |
| Productos de alimentación regular | 452 |

La extensión de una descripción se utilizó como indicador preliminar de priorización y no como medida definitiva de calidad SEO o AEO.

La optimización del catálogo representa una oportunidad para mejorar la disponibilidad de información relevante para los consumidores, los motores de búsqueda y los sistemas de respuesta basados en inteligencia artificial.

## 3. Objetivos

- Automatizar la identificación de fichas con oportunidades de mejora.
- Reducir la carga operativa asociada a la investigación y redacción de contenidos.
- Mejorar la estructuración semántica de la información de productos.
- Facilitar la interpretación de los contenidos por motores de búsqueda y sistemas de respuesta.
- Incorporar mecanismos de trazabilidad y control de calidad.
- Mantener la intervención humana como requisito previo a la publicación.

## 4. Vinculación con Growth Marketing

El proyecto se vincula principalmente con las etapas de Acquisition y Activation del framework AARRR.

### Acquisition

La optimización SEO y AEO busca mejorar las condiciones para que los productos puedan ser descubiertos mediante búsquedas tradicionales y consultas realizadas en motores de respuesta basados en inteligencia artificial.

### Activation

La disponibilidad de información clara, estructurada y relevante puede contribuir a reducir incertidumbres durante la evaluación de un producto y facilitar el avance del usuario dentro del recorrido de compra.

Estos efectos constituyen hipótesis de Growth que deberán validarse mediante mediciones posteriores. La POC no demuestra todavía incrementos de tráfico, posicionamiento o conversión.

## 5. Stack tecnológico

| Tecnología | Función |
|---|---|
| Python | Orquestación y lógica condicional |
| CrewAI | Framework multiagente |
| Google Gemini | Modelo de lenguaje |
| ScrapeWebsiteTool | Extracción de información de sitios web |
| Google Sheets API | Entrada, almacenamiento y seguimiento |
| gspread | Integración de Python con Google Sheets |
| Google Cloud | Autenticación mediante cuenta de servicio |
| JSON / JSONC | Configuración e intercambio de información |
| uv | Gestión de dependencias y entorno |
| Git y GitHub | Control de versiones y documentación |

El entorno utilizado durante el desarrollo fue Python 3.12.10 y CrewAI 1.15.45, con el modelo Gemini 3.5 Flash Lite.

## 6. Arquitectura multiagente

El sistema está compuesto por tres agentes especializados que colaboran mediante un flujo de ejecución condicional.

### Agente 1 — AEO Auditor

Responsable de evaluar la ficha actual del producto mediante una rúbrica interna de calidad.

Funciones:

- Analizar la identificación del producto.
- Evaluar atributos y descripción.
- Identificar intenciones de búsqueda.
- Revisar preguntas frecuentes y metadatos SEO.
- Calcular el AEO Score.
- Detectar inconsistencias y datos faltantes.
- Decidir si la ficha debe conservarse o investigarse.

Decisiones posibles:

- CONSERVAR
- INVESTIGAR

### Agente 2 — Product Researcher

Responsable de investigar y recopilar información de fuentes oficiales.

Funciones:

- Consultar la URL oficial proporcionada.
- Verificar la identidad del producto.
- Recuperar atributos, ingredientes y composición nutricional.
- Identificar beneficios y recomendaciones del fabricante.
- Registrar fuentes, evidencia y contradicciones.
- Determinar si existe información suficiente para optimizar.

Decisiones posibles:

- OPTIMIZAR
- OPTIMIZAR_PARCIAL
- REVISION_HUMANA

La optimización parcial está contemplada en la lógica del sistema, aunque no fue validada como recorrido independiente durante las pruebas principales.

### Agente 3 — Content Optimizer

Responsable de generar una propuesta de contenido a partir de los resultados de auditoría e investigación.

Entregables:

- Descripción optimizada.
- Estructura semántica HTML.
- Atributos estructurados.
- Beneficios documentados.
- Preguntas frecuentes.
- Título SEO.
- Meta descripción.
- Fuentes y trazabilidad.
- Observaciones para el revisor.

Toda propuesta requiere aprobación humana.

## 7. Diagrama de funcionamiento

```mermaid
flowchart TD
    A["Google Sheets: catálogo"] --> B["Disparador manual: run_automation.py"]
    B --> C["AEO Auditor"]
    C --> D{"Decisión de auditoría"}
    D -->|CONSERVAR| E["Conservar ficha"]
    D -->|INVESTIGAR| F["Product Researcher"]
    G["URL oficial / ScrapeWebsiteTool"] --> F
    F --> H{"Identidad y evidencia suficientes"}
    H -->|No| I["REVISION_HUMANA"]
    H -->|Sí| J["Content Optimizer"]
    J --> K["Google Sheets: propuesta"]
    K --> L{"Validación humana"}
    L -->|Aprobado| M["APROBADO"]
    L -->|Requiere ajustes| N["REQUIERE_AJUSTES"]
    L -->|Rechazado| O["RECHAZADO"]
    N -->|Reprocesamiento autorizado manualmente| B
    C -.-> P["Registro de auditoría"]
    F -.-> Q["Registro de investigación"]
    J -.-> R["Registro de optimización"]
    B -.-> S["Resumen de ejecución y Run ID"]
```

La lógica de decisión combina recomendaciones generadas por los agentes con restricciones determinísticas implementadas en Python.

## 8. Metodología de evaluación: AEO Score

El AEO Score es una métrica interna desarrollada para priorizar oportunidades de optimización.

| Dimensión | Puntuación máxima |
|---|---:|
| Identificación del producto | 15 |
| Atributos | 20 |
| Calidad y estructura de la descripción | 20 |
| Intenciones de búsqueda | 20 |
| Preguntas frecuentes | 15 |
| Metadatos SEO | 10 |
| **Total** | **100** |

### Clasificación

| Puntuación | Clasificación |
|---|---|
| 80–100 | OPTIMIZADO |
| 50–79 | MEJORABLE |
| 0–49 | DEFICIENTE |

La existencia de inconsistencias críticas puede requerir investigación independientemente de la puntuación obtenida.

El AEO Score no constituye una métrica oficial de Google, ChatGPT, Gemini ni otros motores de respuesta. Tampoco representa una medición directa de visibilidad, posicionamiento o exactitud factual.

## 9. Integración con Google Sheets

Google Sheets funciona como interfaz operativa del sistema.

| Pestaña | Función |
|---|---|
| 01_Catalogo | Datos de entrada y estado de procesamiento |
| 02_Auditoria | Evaluaciones, puntuaciones y decisiones |
| 03_Investigacion | Datos recuperados, fuentes y evidencia |
| 04_Optimizacion | Propuestas de contenido y revisión humana |

Cada ejecución genera un Run ID único que permite relacionar los resultados de las distintas etapas.

Los resultados se incorporan mediante nuevas filas, conservando el historial de ejecuciones.

## 10. Estructura del repositorio

```text
alem_aeo_agent_system/
├── agents/
│   ├── especialista_en_auditora_seo_.jsonc
│   ├── especialista_en_investigacin_.jsonc
│   └── especialista_en_optimizacin_d.jsonc
├── tools/
│   └── google_sheets.py
├── evidence/
├── knowledge/
├── skills/
├── crew.jsonc
├── flow.py
├── run_automation.py
├── review.py
├── test_input.json
├── pyproject.toml
├── uv.lock
├── .env.example
├── .gitignore
└── README.md
```

Los archivos de configuración JSONC contienen los roles, objetivos, backstories e instrucciones de los agentes.

## 11. Instalación y configuración

### Requisitos

- Python 3.12 recomendado.
- Git.
- uv.
- Una API Key de Google Gemini.
- Una cuenta de servicio de Google Cloud.
- Una planilla nativa de Google Sheets.

### Clonar el repositorio

```powershell
git clone https://github.com/celigomezsadir-collab/alem-aeo-agent-system.git
cd alem-aeo-agent-system
```

### Instalar las dependencias

```powershell
uv sync
```

### Configurar variables de entorno

Crear un archivo `.env` a partir de `.env.example`.

```powershell
Copy-Item .env.example .env
```

Completar las variables:

```env
GEMINI_API_KEY=
GOOGLE_SHEET_ID=
```

### Configurar Google Cloud

1. Crear o seleccionar un proyecto de Google Cloud.
2. Habilitar Google Sheets API.
3. Crear una cuenta de servicio.
4. Generar una credencial JSON, si las políticas de la organización lo permiten.
5. Crear una carpeta local denominada `credentials`.
6. Guardar la credencial con el nombre:

```text
credentials/google_service_account.json
```

7. Compartir la planilla con la cuenta de servicio mediante permisos de editor.

La credencial no debe incorporarse al repositorio.

### Configurar Google Sheets

Crear las siguientes cuatro pestañas con sus encabezados correspondientes.

#### 01_Catalogo

```text
product_id
nombre
marca
categoria
presentaciones
descripcion_actual
titulo_seo_actual
meta_descripcion_actual
estado_procesamiento
url_fuente_oficial
```

#### 02_Auditoria

```text
product_id
run_id
fecha
identificacion
atributos
descripcion
intenciones
faqs
metadatos
aeo_score
clasificacion
diagnostico
datos_faltantes
accion
```

#### 03_Investigacion

```text
product_id
run_id
fecha
identidad_confirmada
estado_fuentes
datos_verificados
fuentes_urls
evidencia_por_dato
contradicciones
datos_faltantes
accion
```

#### 04_Optimizacion

```text
product_id
run_id
fecha
descripcion_propuesta
atributos
faqs
titulo_seo
meta_descripcion
fuentes_urls
estado_revision
revisor
fecha_revision
observaciones
```

Cada encabezado debe ocupar una columna de la primera fila.

### Verificar la conexión

```powershell
uv run python tools/google_sheets.py
```

## 12. Ejecución del sistema

### Procesar el siguiente producto pendiente

```powershell
uv run python run_automation.py
```

### Procesar un producto específico

```powershell
uv run python run_automation.py --product-id POC-002
```

El producto debe existir en la pestaña `01_Catalogo` y tener el estado `PENDIENTE`.

El sistema selecciona un producto por ejecución.

### Sincronizar decisiones humanas

```powershell
uv run python review.py
```

### Resultados locales

Los resultados JSON y resúmenes de ejecución se almacenan en:

```text
outputs/flow/
```

Los archivos de cada etapa pueden sobrescribirse durante nuevas ejecuciones. Los resúmenes identificados mediante Run ID permiten conservar registros individuales.

Las evidencias seleccionadas se almacenan en `evidence/`.

## 13. Human in the Loop

El sistema incorpora una instancia de revisión humana antes de cualquier eventual publicación.

El revisor debe completar los campos correspondientes en la pestaña `04_Optimizacion`.

Estados disponibles:

- APROBADO
- REQUIERE_AJUSTES
- RECHAZADO

El módulo `review.py` comprueba que exista una decisión válida, un responsable y una fecha de revisión. Las solicitudes de ajustes y rechazos requieren observaciones.

Posteriormente, sincroniza la decisión con el catálogo.

Cuando una propuesta requiere ajustes, el responsable puede autorizar manualmente su reprocesamiento cambiando el estado del producto a `PENDIENTE`.

La revisión no implica publicación automática en Tiendanube.

## 14. Validación de la POC

Se realizaron pruebas funcionales con productos del catálogo y un caso controlado simulado.

| Caso | Escenario | Agentes | Resultado |
|---|---|---:|---|
| POC-001 | Ficha con inconsistencias | 2 | REVISION_HUMANA |
| POC-002 V1 | Ficha deficiente recuperable | 3 | PENDIENTE_APROBACION |
| POC-002 V2 | Reprocesamiento con prompts mejorados | 3 | PENDIENTE_APROBACION |
| POC-003 | Identidad ambigua y evidencia insuficiente | 2 | REVISION_HUMANA |
| POC-004 | Ficha optimizada simulada | 1 | CONSERVAR |

También se validaron:

- Solicitud humana de ajustes.
- Reprocesamiento de productos.
- Manejo controlado de excepciones.
- Normalización de campos JSON.
- Sincronización de una aprobación humana simulada.

### Resultados funcionales

- Tres agentes especializados implementados.
- Tres recorridos principales validados.
- Cuatro casos de prueba.
- Integración operativa con Google Sheets.
- Registro de ejecuciones mediante identificadores únicos.
- Cero publicaciones automáticas.

La aprobación final fue realizada exclusivamente para validar el funcionamiento de la POC y no constituye una autorización comercial del contenido.

## 15. Iteración y mejora continua

Durante las primeras ejecuciones se identificaron problemas relacionados con afirmaciones comerciales no verificadas, omisión de ingredientes, estructura semántica y trazabilidad de las afirmaciones.

A partir de la revisión humana se reforzaron las instrucciones de los agentes investigador y optimizador.

La evaluación cualitativa interna de diez criterios mostró la siguiente evolución:

| Indicador | V1 | V2 |
|---|---:|---:|
| Criterios plenamente cumplidos | 4/10 | 8/10 |
| Cumplimiento | 40% | 80% |

La mejora de 40 puntos porcentuales corresponde a una comparación cualitativa de dos propuestas generadas para un mismo producto.

No constituye una medición estadística del rendimiento general del sistema ni de su impacto comercial.

## 16. Seguridad y privacidad

El proyecto utiliza variables de entorno y credenciales locales para acceder a servicios externos.

Los siguientes archivos y directorios se excluyen mediante `.gitignore`:

- `.env`
- `credentials/`
- `.venv/`
- `outputs/`
- Logs de ejecución.

El catálogo completo de la empresa no forma parte del repositorio.

La POC utiliza una selección limitada de fichas de productos, sin incorporar información de clientes, costos, márgenes, stock ni condiciones comerciales confidenciales.

La información de productos procesada se transmite al proveedor del modelo de lenguaje. Por ello, deben utilizarse únicamente datos autorizados para dicho tratamiento.

## 17. Limitaciones actuales

- Disparador manual.
- Procesamiento individual de productos.
- Dependencia de URLs oficiales proporcionadas previamente.
- Variabilidad de las respuestas del modelo.
- Posibles inconsistencias en la estructura JSON generada.
- Trazabilidad factual todavía incompleta.
- Dependencia de disponibilidad y cuotas de APIs externas.
- Necesidad de supervisión humana.
- Validación del revisor basada en campos de la planilla.
- Ausencia de integración directa de publicación con Tiendanube.
- Alcance inicial limitado operativamente a productos de alimentación regular.
- Ausencia de mediciones reales de posicionamiento AEO, tráfico y conversión.

El sistema constituye una prueba de concepto funcional y no una implementación productiva completamente automatizada.

## 18. Roadmap

Posibles evoluciones futuras:

- Procesamiento por lotes.
- Validación de respuestas mediante esquemas Pydantic.
- Búsqueda automatizada de fuentes oficiales.
- Validación más estricta de identidad y evidencia.
- Incorporación automática de observaciones humanas al reprocesamiento.
- Integración con APIs de ecommerce.
- Dashboard de cobertura y calidad del catálogo.
- Medición del tiempo operativo ahorrado.
- Seguimiento de tráfico procedente de motores de respuesta.
- Experimentación sobre visibilidad, adquisición y conversión.

## 19. Autora

**Celina Gómez Sadir**

Profesional de Relaciones Públicas y Marketing Digital, con foco en Growth Marketing, Ecommerce y automatización de procesos.

Proyecto desarrollado en el marco de la formación en Growth Marketing, utilizando un caso de aplicación de Veterinaria Alem.
