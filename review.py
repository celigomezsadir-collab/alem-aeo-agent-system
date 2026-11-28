
from tools.google_sheets import (
    connect_google_sheets,
    update_product_status
)


VALID_DECISIONS = {
    "APROBADO",
    "RECHAZADO",
    "REQUIERE_AJUSTES"
}


def validate_review(record):

    decision = str(
        record.get("estado_revision", "")
    ).strip().upper()

    reviewer = str(
        record.get("revisor", "")
    ).strip()

    review_date = str(
        record.get("fecha_revision", "")
    ).strip()

    observations = str(
        record.get("observaciones", "")
    ).strip()

    if decision not in VALID_DECISIONS:
        return False, "No existe una decision humana definitiva."

    if not reviewer:
        return False, "Falta identificar al revisor."

    if not review_date:
        return False, "Falta la fecha de revision."

    if decision in {
        "RECHAZADO",
        "REQUIERE_AJUSTES"
    } and not observations:
        return False, "Falta justificar la decision."

    return True, "Revision valida."


def sync_reviews():

    spreadsheet = connect_google_sheets()

    catalog = spreadsheet.worksheet(
        "01_Catalogo"
    )

    optimization = spreadsheet.worksheet(
        "04_Optimizacion"
    )

    catalog_records = catalog.get_all_records()

    optimization_records = (
        optimization.get_all_records()
    )

    latest_reviews = {}

    # Conservar la ultima propuesta registrada
    # para cada producto.

    for record in optimization_records:

        product_id = record.get("product_id")

        if product_id:
            latest_reviews[product_id] = record

    updated = 0
    skipped = 0

    print("\n=== ALEM AEO HUMAN REVIEW ===")

    for row_number, product in enumerate(
        catalog_records,
        start=2
    ):

        product_id = product["product_id"]

        current_status = str(
            product.get("estado_procesamiento", "")
        ).strip().upper()

        if current_status != "PENDIENTE_APROBACION":
            continue

        review = latest_reviews.get(product_id)

        if not review:
            continue

        valid, message = validate_review(review)

        if not valid:

            print(
                f"{product_id}: {message}"
            )

            skipped += 1
            continue

        decision = str(
            review["estado_revision"]
        ).strip().upper()

        update_product_status(
            spreadsheet,
            row_number,
            decision
        )

        print("\nProducto:", product["nombre"])
        print("Run ID:", review["run_id"])
        print("Revisor:", review["revisor"])
        print("Estado anterior:", current_status)
        print("Nuevo estado:", decision)
        print("Publicacion automatica: NO")

        updated += 1

    print("\n=== RESUMEN DE REVISION ===")
    print("Productos actualizados:", updated)
    print("Revisiones pendientes o invalidas:", skipped)


if __name__ == "__main__":
    sync_reviews()
