"""Run the exported flow using a fresh graph for each turn."""
import asyncio
from contextlib import ExitStack
import json
from pathlib import Path
import tempfile
from unittest.mock import patch

from lfx.graph import Graph

from dwh_agent import anketa
from dwh_agent.local_server import LocalServer

FLOW = Path(__file__).with_name("anketa.json")


async def turn(text, session="demo"):
    graph = Graph.from_payload(json.loads(FLOW.read_text(encoding="utf-8")))
    result, = await graph.arun(inputs=[{"input_value": text}], session_id=session, types=["chat"])
    output, = result.outputs
    answer = output.results["message"].text
    print(f"Вы ({session}): {text}\nАссистент: {answer}\n", flush=True)
    return answer


async def verify():
    with tempfile.TemporaryDirectory() as folder, patch.object(anketa, "VAR_DIR", Path(folder)):
        first = await turn("/start")
        assert "0 из 7" in first
        response = await turn(
            "Меня зовут Анна. Мой стек — Python и PostgreSQL. Мой уровень — начинающий аналитик. "
            "Моя цель — учёт поздних возвратов и пересчёт продаж. Предметная область — розничная торговля. "
            "Источники данных — кассовые чеки."
        )
        assert "6 из 7" in response and "Как часто" in response
        other = await turn("/start", "second")
        assert "0 из 7" in other
        response = await turn("Ежедневно")
        for expected in ("7/7", "Анна", "ежедневно", "sales.md", "modeling", "quality"):
            assert expected in response, expected
        cleared = await turn("/clear")
        assert "0 из 7" in cleared


if __name__ == "__main__":
    with ExitStack() as servers:
        for model in ("local-embedding", "local-4b"):
            servers.enter_context(LocalServer(model))
        asyncio.run(verify())
