import os
from pathlib import Path

from dotenv import load_dotenv
from psycopg.conninfo import make_conninfo

_env_path = Path(__file__).resolve().with_name(".env")
if _env_path.is_file():
    load_dotenv(dotenv_path=_env_path, override=True)


def get_connection_uri():
    return make_conninfo(
        host=os.environ["AZURE_PG_HOST"],
        dbname=os.environ["AZURE_PG_NAME"],
        user=os.environ["AZURE_PG_USER"],
        password=os.environ["AZURE_PG_PASSWORD"],
        sslmode=os.environ["AZURE_PG_SSLMODE"],
    )