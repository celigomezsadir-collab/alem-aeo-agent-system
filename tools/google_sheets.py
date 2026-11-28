
import os
from pathlib import Path

import gspread
from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

CREDENTIALS_PATH = (
    BASE_DIR
    / "credentials"
    / "google_service_account.json"
)

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets"
]


def connect_google_sheets():

    spreadsheet_id = os.getenv("GOOGLE_SHEET_ID")

    if not spreadsheet_id:
        raise ValueError(
            "Falta GOOGLE_SHEET_ID en el archivo .env"
        )

    if not CREDENTIALS_PATH.exists():
        raise FileNotFoundError(
            "No se encontraron las credenciales de Google."
        )

    client = gspread.service_account(
        filename=str(CREDENTIALS_PATH),
        scopes=SCOPES
    )

    spreadsheet = client.open_by_key(spreadsheet_id)

    return spreadsheet


def test_connection():

    spreadsheet = connect_google_sheets()

    print("Conexion exitosa con Google Sheets")
    print("Planilla:", spreadsheet.title)

    print("\nPestanas disponibles:")

    for worksheet in spreadsheet.worksheets():
        print("-", worksheet.title)

    catalog = spreadsheet.worksheet("01_Catalogo")

    records = catalog.get_all_records()

    print("\nProductos encontrados:", len(records))

    print("\nColumnas del catalogo:")

    for column in catalog.row_values(1):
        print("-", column)


if __name__ == "__main__":
    test_connection()


# FUNCIONES DE ESCRITURA Y PROCESAMIENTO

import json
from datetime import datetime
from uuid import uuid4


def serialize(value):
    if value is None:
        return ""

    if isinstance(value, (dict, list)):
        return json.dumps(
            value,
            ensure_ascii=False
        )

    return value


def generate_run_id():
    return uuid4().hex


def current_date():
    return datetime.now().astimezone().isoformat(
        timespec="seconds"
    )


def get_pending_product(spreadsheet, product_id=None):
    worksheet = spreadsheet.worksheet("01_Catalogo")

    records = worksheet.get_all_records()

    for row_number, record in enumerate(records, start=2):

        status = str(
            record.get("estado_procesamiento", "")
        ).strip().upper()

        if status != "PENDIENTE":
            continue

        if product_id and record["product_id"] != product_id:
            continue

        product = dict(record)

        product.pop("estado_procesamiento", None)

        return row_number, product

    return None, None


def update_product_status(
    spreadsheet,
    row_number,
    status
):
    worksheet = spreadsheet.worksheet("01_Catalogo")

    headers = worksheet.row_values(1)

    column = headers.index(
        "estado_procesamiento"
    ) + 1

    worksheet.update_cell(
        row_number,
        column,
        status
    )


def append_record(spreadsheet, sheet_name, data):
    worksheet = spreadsheet.worksheet(sheet_name)

    headers = worksheet.row_values(1)

    unknown = set(data) - set(headers)

    if unknown:
        raise ValueError(
            f"Columnas desconocidas: {unknown}"
        )

    row = [
        serialize(data.get(header, ""))
        for header in headers
    ]

    worksheet.append_row(
        row,
        value_input_option="RAW"
    )


def save_audit(spreadsheet, data, run_id):

    scores = data.get("scores", {})

    record = {
        "product_id": data["product_id"],
        "run_id": run_id,
        "fecha": current_date(),
        "identificacion": scores.get("identificacion"),
        "atributos": scores.get("atributos"),
        "descripcion": scores.get("descripcion"),
        "intenciones": scores.get("intencion_busqueda"),
        "faqs": scores.get("preguntas_frecuentes"),
        "metadatos": scores.get("metadatos_seo"),
        "aeo_score": data.get("aeo_score_total"),
        "clasificacion": data.get("clasificacion"),
        "diagnostico": data.get("motivo_decision"),
        "datos_faltantes": data.get("datos_faltantes"),
        "accion": data.get("accion_recomendada")
    }

    append_record(
        spreadsheet,
        "02_Auditoria",
        record
    )


def save_research(spreadsheet, data, run_id):

    sources = data.get("fuentes_consultadas") or []

    verified_data = {
        "marca": data.get("marca_verificada"),
        "especie": data.get("especie"),
        "etapa_de_vida": data.get("etapa_de_vida"),
        "presentaciones": data.get(
            "presentaciones_verificadas"
        ),
        "atributos": data.get("atributos_verificados"),
        "ingredientes": data.get("ingredientes"),
        "composicion": data.get("composicion_nutricional"),
        "beneficios": data.get("beneficios_verificados"),
        "recomendaciones": data.get(
            "recomendaciones_del_fabricante"
        )
    }

    record = {
        "product_id": data["product_id"],
        "run_id": run_id,
        "fecha": current_date(),
        "identidad_confirmada": data.get(
            "identidad_confirmada"
        ),
        "estado_fuentes": data.get("estado_investigacion"),
        "datos_verificados": verified_data,
        "fuentes_urls": [
            source.get("url")
            for source in sources
            if isinstance(source, dict)
        ],
        "evidencia_por_dato": {
            "fuentes": sources,
            "evidencia": data.get("evidencia_textual"),
            "confianza": data.get("nivel_confianza")
        },
        "contradicciones": data.get("contradicciones"),
        "datos_faltantes": data.get("datos_faltantes"),
        "accion": data.get("accion_recomendada")
    }

    append_record(
        spreadsheet,
        "03_Investigacion",
        record
    )


def save_optimization(spreadsheet, data, run_id):

    sources = data.get("fuentes_utilizadas") or []

    record = {
        "product_id": data["product_id"],
        "run_id": run_id,
        "fecha": current_date(),
        "descripcion_propuesta": data.get(
            "descripcion_optimizada"
        ),
        "atributos": data.get("atributos_estructurados"),
        "faqs": data.get("preguntas_frecuentes"),
        "titulo_seo": data.get("titulo_seo"),
        "meta_descripcion": data.get(
            "meta_descripcion_seo"
        ),
        "fuentes_urls": [
            source.get("url")
            for source in sources
            if isinstance(source, dict)
        ],
        "estado_revision": data.get(
            "estado_contenido",
            "BLOQUEADO"
        ),
        "revisor": "",
        "fecha_revision": "",
        "observaciones": data.get(
            "observaciones_para_el_revisor"
        )
    }

    append_record(
        spreadsheet,
        "04_Optimizacion",
        record
    )
