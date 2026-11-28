
import json
import json5
import re
from pathlib import Path

from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from crewai_tools import ScrapeWebsiteTool


# CONFIGURACION GENERAL

BASE_DIR = Path(__file__).resolve().parent
OUTPUTS = BASE_DIR / "outputs" / "flow"

OUTPUTS.mkdir(parents=True, exist_ok=True)
load_dotenv(BASE_DIR / ".env")

CONFIG = json.loads(
    (BASE_DIR / "crew.jsonc").read_text(
        encoding="utf-8-sig"
    )
)


# FUNCIONES AUXILIARES

def load_product():
    data = json.loads(
        (BASE_DIR / "test_input.json").read_text(
            encoding="utf-8-sig"
        )
    )

    product = data["product_data"]

    if not product.get("product_id") or not product.get("nombre"):
        raise ValueError("Faltan datos de identificacion.")

    return product


def save_results(filename, data):
    path = OUTPUTS / filename

    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    print(f"Resultado guardado: {path.name}")


def parse_output(result):
    raw = result.raw.strip()

    raw = re.sub(
        r"^```(?:json)?\s*|\s*```$",
        "",
        raw
    )

    data = json.loads(raw)

    if not isinstance(data, dict):
        raise ValueError("La respuesta no es un objeto JSON.")

    return data


def validate_output(data, product, field, allowed):
    if data.get("product_id") != product["product_id"]:
        raise ValueError("El identificador no coincide.")

    if data.get(field) not in allowed:
        raise ValueError(f"Decision invalida: {field}")

    return data


# CONSTRUCCION DE AGENTES


def build_agent(agent_name):
    path = BASE_DIR / "agents" / f"{agent_name}.jsonc"

    config = json5.loads(
        path.read_text(encoding="utf-8-sig")
    )

    tools = []

    if "ScrapeWebsiteTool" in config.get("tools", []):
        tools.append(ScrapeWebsiteTool())

    return Agent(
        role=config["role"],
        goal=config["goal"],
        backstory=config["backstory"],
        llm=config["llm"],
        tools=tools,
        allow_delegation=False,
        verbose=True,
        max_iter=5
    )



# EJECUCION INDIVIDUAL DE TAREAS

def run_stage(index, product, previous=None):
    config = CONFIG["tasks"][index]

    agent = build_agent(config["agent"])

    description = config["description"].replace(
        "{product_data}",
        json.dumps(product, ensure_ascii=False)
    )

    if previous:
        description += (
            "\n\nRESULTADOS DE LAS ETAPAS ANTERIORES:\n"
            + json.dumps(previous, ensure_ascii=False)
        )

    task = Task(
        description=description,
        expected_output=config["expected_output"],
        agent=agent
    )

    crew = Crew(
        agents=[agent],
        tasks=[task],
        process=Process.sequential,
        memory=False,
        verbose=True
    )

    result = crew.kickoff()

    return parse_output(result)


# ETAPA 1: AUDITORIA

def run_audit(product):
    result = run_stage(0, product)

    # Normalizar variantes de nombres de campos.
    scores = result.get("scores", {})

    if "faq" in scores and "preguntas_frecuentes" not in scores:
        scores["preguntas_frecuentes"] = scores.pop("faq")

    save_results("auditoria.json", result)

    validate_output(
        result,
        product,
        "accion_recomendada",
        ["CONSERVAR", "INVESTIGAR"]
    )

    limits = {
        "identificacion": 15,
        "atributos": 20,
        "descripcion": 20,
        "intencion_busqueda": 20,
        "preguntas_frecuentes": 15,
        "metadatos_seo": 10
    }

    scores = result["scores"]

    for key, limit in limits.items():
        value = scores[key]

        if type(value) is not int or not 0 <= value <= limit:
            raise ValueError("Puntuacion invalida.")

    if sum(scores[k] for k in limits) != result["aeo_score_total"]:
        raise ValueError("El AEO Score no coincide.")

    if result["accion_recomendada"] == "CONSERVAR":
        if (
            result["aeo_score_total"] < 80
            or result.get("requiere_investigacion") is not False
        ):
            raise ValueError("Decision de conservar inconsistente.")

    return result


# ETAPA 2: INVESTIGACION

def run_research(product, audit):
    result = run_stage(
        1,
        product,
        {"auditoria": audit}
    )

    save_results("investigacion.json", result)

    return validate_output(
        result,
        product,
        "accion_recomendada",
        [
            "OPTIMIZAR",
            "OPTIMIZAR_PARCIAL",
            "REVISION_HUMANA"
        ]
    )


# ETAPA 3: OPTIMIZACION

def run_optimizer(product, audit, research):
    result = run_stage(
        2,
        product,
        {
            "auditoria": audit,
            "investigacion": research
        }
    )

    result.pop("requiere_apropiacion_humana", None)
    result["requiere_aprobacion_humana"] = True

    save_results("optimizacion.json", result)

    return validate_output(
        result,
        product,
        "estado_contenido",
        ["PENDIENTE_APROBACION", "BLOQUEADO"]
    )


# CONTROL DEL FLUJO

def main():
    product = load_product()

    summary = {
        "product_id": product["product_id"],
        "product_name": product["nombre"],
        "agentes_ejecutados": [],
        "estado_final": "EN_PROCESO",
        "publicacion_autorizada": False
    }

    # Evitar confundir resultados de distintas ejecuciones.
    for filename in [
        "auditoria.json",
        "investigacion.json",
        "optimizacion.json",
        "resumen_flujo.json"
    ]:
        (OUTPUTS / filename).unlink(missing_ok=True)

    try:
        print("\n=== ALEM AEO AGENT SYSTEM ===")
        print(product["nombre"])

        # AUDITORIA
        print("\nETAPA 1: AUDITORIA")

        summary["agentes_ejecutados"].append("AEO Auditor")
        audit = run_audit(product)

        summary["aeo_score_inicial"] = audit["aeo_score_total"]

        if audit["accion_recomendada"] == "CONSERVAR":
            summary["estado_final"] = "CONSERVAR"
            return

        # INVESTIGACION
        print("\nETAPA 2: INVESTIGACION")

        summary["agentes_ejecutados"].append("Product Researcher")
        research = run_research(product, audit)

        action = research["accion_recomendada"]
        status = research.get("estado_investigacion")

        summary["estado_investigacion"] = status

        valid_route = (
            (
                action == "OPTIMIZAR"
                and status == "VERIFICADO"
                and research.get("informacion_suficiente") is True
            )
            or (
                action == "OPTIMIZAR_PARCIAL"
                and status == "PARCIALMENTE_VERIFICADO"
            )
        )

        if (
            not valid_route
            or research.get("identidad_confirmada") is not True
            or not research.get("fuentes_consultadas")
            or research.get("contradicciones")
        ):
            summary["estado_final"] = "REVISION_HUMANA"
            summary["motivo"] = research.get("motivo_decision")
            return

        # OPTIMIZACION
        print("\nETAPA 3: OPTIMIZACION")

        summary["agentes_ejecutados"].append("Content Optimizer")

        optimized = run_optimizer(
            product,
            audit,
            research
        )

        summary["estado_final"] = optimized["estado_contenido"]
        summary["requiere_aprobacion_humana"] = True

    
    except Exception as error:
        import traceback

        summary["estado_final"] = "ERROR_CONTROLADO"
        summary["motivo"] = type(error).__name__
        summary["detalle_error"] = str(error)
        summary["detalle_error"] = str(error)

        print(f"Error: {type(error).__name__}")
        print(f"Detalle: {error}")

        traceback.print_exc()

    finally:
        save_results("resumen_flujo.json", summary)

        print("\n=== RESULTADO FINAL ===")
        print(json.dumps(
            summary,
            ensure_ascii=False,
            indent=2
        ))


if __name__ == "__main__":
    main()
