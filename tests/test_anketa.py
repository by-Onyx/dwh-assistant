import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock

from dwh_agent.anketa import record_answer


class QuestionnaireTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "memory.json"
        self.model = Mock()

    def turn(self, message, session="one"):
        return record_answer(message, session, path=self.path, llm=self.model)

    def test_short_reply_is_grounded_in_current_question(self):
        self.turn("/remember name Анна")
        self.model.complete.return_value = json.dumps({
            "updates": [{"key": "stack", "value": "SQL", "evidence": "SQL"}],
        })
        result = self.turn("SQL")
        self.assertIn("стеком", self.model.complete.call_args.args[0][0]["content"])
        self.assertEqual(result["missing"][0], "level")
        self.assertEqual(result["facts"], {"name": "Анна", "stack": "SQL"})

    def test_invalid_extraction_does_not_replace_profile(self):
        self.turn("/remember name Анна")
        self.model.complete.side_effect = ["broken", json.dumps({
            "updates": [{"key": "name", "value": "Ева", "evidence": "Ева"}],
        })]
        result = self.turn("SQL")
        self.assertIn("error", result)
        self.assertEqual(self.turn("/profile")["facts"], {"name": "Анна"})

    def test_resume_and_clear_are_session_scoped(self):
        self.turn("/remember name Анна", "session:1")
        self.turn("/remember name Иван", "session:2")
        self.assertEqual(self.turn("/start", "session:1")["missing"][0], "stack")
        self.assertEqual(self.turn("/clear", "session:1")["facts"], {})
        self.assertEqual(self.turn("/profile", "session:2")["facts"]["name"], "Иван")
        self.model.complete.assert_not_called()
