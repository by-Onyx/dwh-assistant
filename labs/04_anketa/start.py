"""Start the two local models and Langflow with the questionnaire loaded."""
from contextlib import ExitStack
from getpass import getpass
import os
from pathlib import Path
import subprocess
import sys

from dwh_agent.local_server import LocalServer
from dwh_agent.paths import VAR_DIR


def main():
    directory = Path(__file__).resolve().parent
    env = dict(os.environ, LANGFLOW_LOAD_FLOWS_PATH=str(directory),
               LANGFLOW_CONFIG_DIR=str(VAR_DIR / "langflow"), LANGFLOW_DO_NOT_TRACK="true")
    env.setdefault("LANGFLOW_SUPERUSER", "anketa")
    if not env.get("LANGFLOW_SUPERUSER_PASSWORD"):
        env["LANGFLOW_SUPERUSER_PASSWORD"] = getpass("Пароль локального Langflow (при первом запуске задайте новый): ")
    if not env["LANGFLOW_SUPERUSER_PASSWORD"]:
        raise SystemExit("Требуется пароль локального Langflow")
    with ExitStack() as servers:
        for backend in ("local-embedding", "local-4b"):
            servers.enter_context(LocalServer(backend, cpu="--cpu" in sys.argv))
        return subprocess.call(
            [sys.executable, "-m", "langflow", "run", "--host", "127.0.0.1", "--port", "7860"],
            env=env,
        )


if __name__ == "__main__":
    raise SystemExit(main())
