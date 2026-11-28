
import argparse

from flow import (
    run_audit,
    run_research,
    run_optimizer,
    save_results
)

from tools.google_sheets import (
    connect_google_sheets,
    get_pending_product,
    update_product_status,
    generate_run_id,
    current_date,
    save_audit,
    save_research,
    save_optimization
)


def process_product(product_id=None):

    spreadsheet = connect_google_sheets()

    row_number, product = get_pending_product(
        spreadsheet,
        product_id
    )

    if product is None:
        print("No hay productos pendientes para procesar.")
        return

    run_id = generate_run_id()

    summary = {
        "run_id": run_id,
        "fecha": current_date(),
        "product_id": product["product_id"],
        "product_name": product["nombre"],
        "agentes_ejecutados": [],
        "estado_final": "EN_PROCESO",
        "publicacion_autorizada": False
    }

    print("\n=== ALEM AEO AGENT SYSTEM ===")
    print("Producto:", product["nombre"])
    print("Run ID:", run_id)

    update_product_status(
        spreadsheet,
        row_number,
        "EN_PROCESO"
    )

    try:

        # ETAPA 1: AUDITORIA

        print("\nETAPA 1: AUDITORIA")

        summary["agentes_ejecutados"].append(
            "AEO Auditor"
        )

        audit = run_audit(product)

        save_audit(
            spreadsheet,
            audit,
            run_id
        )

        summary["aeo_score_inicial"] = audit[
            "aeo_score_total"
        ]

        if audit["accion_recomendada"] == "CONSERVAR":

            summary["estado_final"] = "CONSERVAR"

            return

        # ETAPA 2: INVESTIGACION

        print("\nETAPA 2: INVESTIGACION")

        summary["agentes_ejecutados"].append(
            "Product Researcher"
        )

        research = run_research(
            product,
            audit
        )

        save_research(
            spreadsheet,
            research,
            run_id
        )

        action = research["accion_recomendada"]

        status = research.get(
            "estado_investigacion"
        )

        summary["estado_investigacion"] = status

        valid_route = (
            (
                action == "OPTIMIZAR"
                and status == "VERIFICADO"
                and research.get(
                    "informacion_suficiente"
                ) is True
            )
            or (
                action == "OPTIMIZAR_PARCIAL"
                and status == "PARCIALMENTE_VERIFICADO"
                and research.get(
                    "informacion_suficiente"
                ) is True
            )
        )

        if (
            not valid_route
            or not product.get("url_fuente_oficial")
            or research.get(
                "identidad_confirmada"
            ) is not True
            or not research.get("fuentes_consultadas")
            or research.get("contradicciones")
        ):

            summary["estado_final"] = "REVISION_HUMANA"

            summary["motivo"] = research.get(
                "motivo_decision"
            )

            return

        # ETAPA 3: OPTIMIZACION

        print("\nETAPA 3: OPTIMIZACION")

        summary["agentes_ejecutados"].append(
            "Content Optimizer"
        )

        optimized = run_optimizer(
            product,
            audit,
            research
        )

        save_optimization(
            spreadsheet,
            optimized,
            run_id
        )

        summary["estado_final"] = (
            optimized["estado_contenido"]
        )

        summary["requiere_aprobacion_humana"] = True

    except Exception as error:

        summary["estado_final"] = "ERROR_CONTROLADO"

        summary["motivo"] = type(error).__name__
        summary["detalle_error"] = str(error)

        print("Error:", type(error).__name__)

    finally:

        # Conservar un registro local de la ejecucion.

        save_results(
            f"{run_id}_resumen.json",
            summary
        )

        # Actualizar el estado final del catalogo.

        try:

            update_product_status(
                spreadsheet,
                row_number,
                summary["estado_final"]
            )

        except Exception as error:

            print(
                "No se pudo actualizar el estado:",
                type(error).__name__
            )

        print("\n=== RESULTADO FINAL ===")

        print("Producto:", product["nombre"])

        print(
            "Estado:",
            summary["estado_final"]
        )

        print(
            "Agentes ejecutados:",
            len(summary["agentes_ejecutados"])
        )

        print("Run ID:", run_id)


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--product-id",
        default=None
    )

    args = parser.parse_args()

    process_product(args.product_id)
