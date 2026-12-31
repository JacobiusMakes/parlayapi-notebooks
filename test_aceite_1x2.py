"""Check the Portuguese client handoff without submitting a signup or support form."""

from html import unescape
from pathlib import Path
import re
import unittest
from urllib.parse import parse_qs, urlsplit


PAGE = Path(__file__).resolve().parent / "docs/pt-br/aceite-1x2/index.html"
HTML = PAGE.read_text(encoding="utf-8")
OFFERS = HTML.split("Quem contrata os dados?</h2>", 1)[1]


class ClientHandoff(unittest.TestCase):
    def test_five_minute_use_cases(self):
        row = next(item for item in re.findall(r"<li>(.*?)</li>", OFFERS, re.S)
                   if "960 créditos" in item)
        self.assertRegex(row, r"avaliação pessoal.*pesquisa sem fins comerciais.*rest_5min\">Free")
        self.assertRegex(row, r"análise interna da empresa.*rest_5min_interno\">Starter")

    def test_signup_choices(self):
        choices = {"rest_5min": None, "rest_5min_interno": "starter",
                   "rest_1min": "starter", "fluxo": "business"}
        links = re.findall(r'href="(https://parlay-api.com/signup\?[^"]+)"', HTML)
        self.assertEqual(len(links), len(choices))
        for href in links:
            link = urlsplit(unescape(href))
            query = parse_qs(link.query, keep_blank_values=True, strict_parsing=True)
            label, = query["utm_content"]
            tier = choices.pop(label)
            expected = {"utm_source": ["field_notes"], "utm_medium": ["proposal"],
                        "utm_campaign": ["br_aceite_1x2"], "utm_content": [label]}
            if tier:
                expected.update(tier=[tier], billing_interval=["month"])
            self.assertEqual(query, expected)
            self.assertFalse(link.fragment)

    def test_third_party_route(self):
        self.assertIn("plano pago", OFFERS)
        self.assertIn("marca branca", OFFERS)
        self.assertIn("acordo separado assinado pela ParlayAPI", OFFERS)
        self.assertIn('href="https://parlay-api.com/terms"', OFFERS)
        self.assertIn('href="https://parlay-api.com/support?utm_source=field_notes'
                      '&amp;utm_medium=proposal&amp;utm_campaign=br_aceite_licenca"', OFFERS)
