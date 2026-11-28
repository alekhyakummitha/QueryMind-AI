
import sqlite3
import tempfile
import shutil

from pathlib import Path
from uuid import uuid4


UPLOAD_ROOT = Path(tempfile.gettempdir()) / "querymind_uploads"


def create_upload_database(dataframe):

    UPLOAD_ROOT.mkdir(
        parents=True,
        exist_ok=True
    )

    session_id = uuid4().hex

    session_folder = UPLOAD_ROOT / session_id

    session_folder.mkdir()

    database_path = session_folder / "uploaded.db"

    try:

        connection = sqlite3.connect(database_path)

        try:

            dataframe.to_sql(
                "uploaded_data",
                connection,
                if_exists="fail",
                index=False,
                chunksize=1000
            )

            connection.commit()

        finally:

            connection.close()

        return database_path

    except Exception:

        shutil.rmtree(
            session_folder,
            ignore_errors=True
        )

        raise


def delete_upload_database(database_path):

    database_path = Path(database_path).resolve()

    root = UPLOAD_ROOT.resolve()

    if (
        database_path.name == "uploaded.db"
        and database_path.parent.parent == root
    ):

        shutil.rmtree(database_path.parent)
