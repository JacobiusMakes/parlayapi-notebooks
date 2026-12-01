import contextlib
from copy import deepcopy
import io
import json
from pathlib import Path
import socket
import unittest
from unittest.mock import patch


class RecoveryNotebookTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        notebook = Path(__file__).with_name("first-response-recovery.ipynb")
        cells = json.loads(notebook.read_text())["cells"]
        cls.scope = {}
        log = io.StringIO()
        with patch.object(socket.socket, "connect", side_effect=AssertionError("unexpected request")), contextlib.redirect_stdout(log):
            for cell in cells:
                if cell["cell_type"] == "code":
                    if cell["outputs"] or cell["execution_count"] is not None:
                        raise AssertionError("Publish unexecuted notebook cells")
                    exec(compile("".join(cell["source"]), notebook.name, "exec"), cls.scope)
        cls.output = log.getvalue()

    def test_eight_displayed_cases_and_assertions(self):
        self.assertEqual(len(self.scope["cases"]), 8)
        self.assertEqual(len(self.output.splitlines()), 9)
        self.assertIn("All nine checks passed.", self.output)

    def test_unusable_prices_stay_out_of_the_report(self):
        for value in (True, 0, 1, float("nan"), float("inf"), 10 ** 400, "1.91", None):
            with self.subTest(value=value):
                event = deepcopy(self.scope["event"])
                event["bookmakers"][0]["markets"][0]["outcomes"][0]["price"] = value
                self.assertEqual(self.scope["next_action"](200, [event]), "Missing or invalid decimal price")

    def test_private_error_text_is_not_printed(self):
        private = "fictional-private-marker"
        for status in (401, 403, 429, 500, None):
            with self.subTest(status=status):
                msg = self.scope["next_action"](status, {"detail": {"message": private}})
                self.assertNotIn(private, msg)


if __name__ == "__main__":
    unittest.main()
