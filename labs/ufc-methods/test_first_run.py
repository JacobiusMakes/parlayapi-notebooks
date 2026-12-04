import contextlib
import http.client
import io
import os
import sys
import unittest
from unittest.mock import Mock, patch

import ufc_methods as recipe


class FirstRunTests(unittest.TestCase):
    def read_response(self, body, extra_headers):
        socket = Mock()
        socket.makefile.return_value = io.BytesIO(
            b"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\n"
            b"X-Result-Has-More: false\r\n" + extra_headers + b"\r\n" + body
        )
        response = http.client.HTTPResponse(socket)
        response.begin()
        self.addCleanup(response.close)
        connection = Mock(sock=None)
        connection.getresponse.return_value = response
        try:
            with patch.object(recipe.http.client, "HTTPSConnection", return_value=connection):
                return recipe.fetch("fictional")
        finally:
            connection.request.assert_called_once()
            connection.close.assert_called_once()

    def test_valid_empty_and_truncated_responses(self):
        for headers in (b"", b"Content-Length: 2\r\n"):
            with self.subTest(headers=headers):
                self.assertEqual(self.read_response(b"[]", headers), [])
        for length in (b"12", b"invalid", b"-1", str(recipe.MAX_BYTES + 1).encode()):
            with self.subTest(length=length), self.assertRaises(ValueError):
                self.read_response(b"[]", b"Content-Length: " + length + b"\r\n")
        chunked = b"Transfer-Encoding: chunked\r\n"
        self.assertEqual(self.read_response(b"2\r\n[]\r\n0\r\n\r\n", chunked), [])
        with self.assertRaises(http.client.IncompleteRead):
            self.read_response(b"2\r\n[]\r\n", chunked)

    def test_incomplete_results_never_print_empty_coverage(self):
        with (
            patch.object(sys, "argv", ["recipe"]),
            patch.object(recipe, "fetch", side_effect=recipe.IncompleteCoverage()),
            contextlib.redirect_stdout(io.StringIO()) as output,
            contextlib.redirect_stderr(io.StringIO()) as errors,
        ):
            self.assertEqual(recipe.main(), 1)
            self.assertEqual(output.getvalue(), "")
            self.assertIn("No coverage counts available", errors.getvalue())

    def test_terminal_prompt_and_existing_environment_mode(self):
        for args, tty, expected in (
            (["--prompt-key"], True, "typed"),
            (["--prompt-key"], False, None),
            ([], False, "environment"),
            (["--demo"], True, None),
        ):
            with (
                self.subTest(args=args, tty=tty),
                patch.object(sys, "argv", ["recipe", *args]),
                patch.object(sys.stdin, "isatty", return_value=tty),
                patch.object(recipe.getpass, "getpass", return_value="typed") as prompt,
                patch.dict(os.environ, {"PARLAY_API_KEY": "environment"}),
                patch.object(recipe, "fetch", return_value=[]) as fetch,
                contextlib.redirect_stdout(io.StringIO()),
                contextlib.redirect_stderr(io.StringIO()),
            ):
                self.assertEqual(recipe.main(), int(args == ["--prompt-key"] and not tty))
                self.assertEqual(prompt.call_count, int(args == ["--prompt-key"] and tty))
                if expected:
                    fetch.assert_called_once_with(expected)
                else:
                    fetch.assert_not_called()

    def test_cancelled_or_unavailable_prompt_never_sends(self):
        for error in [EOFError(), recipe.getpass.GetPassWarning()]:
            with (
                self.subTest(error=error),
                patch.object(sys, "argv", ["recipe", "--prompt-key"]),
                patch.object(sys.stdin, "isatty", return_value=True),
                patch.object(recipe.getpass, "getpass", side_effect=error),
                patch.object(recipe, "fetch") as fetch,
                contextlib.redirect_stderr(io.StringIO()),
            ):
                self.assertEqual(recipe.main(), 1)
                fetch.assert_not_called()

    def test_blank_prompt_cannot_fall_back_to_an_existing_key(self):
        with (
            patch.object(sys, "argv", ["recipe", "--prompt-key"]),
            patch.object(sys.stdin, "isatty", return_value=True),
            patch.object(recipe.getpass, "getpass", return_value=" "),
            patch.dict(os.environ, {"PARLAY_API_KEY": "environment"}),
            patch.object(recipe.http.client, "HTTPSConnection") as connection,
            contextlib.redirect_stderr(io.StringIO()),
        ):
            self.assertEqual(recipe.main(), 1)
            connection.assert_not_called()
