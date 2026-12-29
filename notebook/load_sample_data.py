"""Carga los documentos de ejemplo de data/sample_data.json en MongoDB."""

import argparse
import json
import sys
from pathlib import Path

from pymongo.errors import BulkWriteError

# Permite ejecutar el script desde la raíz del proyecto o desde notebook/
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from connect import db  # noqa: E402

DATA_PATH = PROJECT_ROOT / "data" / "sample_data.json"


def load_sample_data(reset: bool = False) -> None:
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"No se encontró el archivo: {DATA_PATH}")

    with DATA_PATH.open("r", encoding="utf-8") as f:
        data = json.load(f)

    editores_docs = data.get("editores", [])
    libros_docs = data.get("libros", [])

    if reset:
        db.editores.delete_many({})
        db.libros.delete_many({})
        print("Colecciones 'editores' y 'libros' vaciadas.")

    if editores_docs:
        try:
            res_ed = db.editores.insert_many(editores_docs, ordered=False)
            print(f"Editores insertados: {len(res_ed.inserted_ids)}")
        except BulkWriteError as exc:
            inserted = exc.details.get("nInserted", 0)
            print(
                f"Editores insertados: {inserted} "
                "(algunos _id ya existían y fueron omitidos)."
            )

    if libros_docs:
        res_lib = db.libros.insert_many(libros_docs)
        print(f"Libros insertados: {len(res_lib.inserted_ids)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Carga data/sample_data.json en las colecciones editores y libros."
    )
    parser.add_argument(
        "--reset",
        action="store_true",
        help="Elimina los documentos previos en editores y libros antes de insertar.",
    )
    args = parser.parse_args()
    load_sample_data(reset=args.reset)
