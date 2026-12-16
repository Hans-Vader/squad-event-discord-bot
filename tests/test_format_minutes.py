#!/usr/bin/env python3
"""Unit tests for utils.format_minutes (readable reminder offsets in the event embed)."""

import os
import sys
import types
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "bot"))

try:
    import discord  # noqa: F401
except ImportError:
    class _AttrStub(types.ModuleType):
        def __getattr__(self, name):
            placeholder = type(name, (), {})
            setattr(self, name, placeholder)
            return placeholder
    sys.modules["discord"] = _AttrStub("discord")
try:
    import dotenv  # noqa: F401
except ImportError:
    dotenv_stub = types.ModuleType("dotenv")
    dotenv_stub.load_dotenv = lambda *a, **kw: None
    sys.modules["dotenv"] = dotenv_stub

import utils  # noqa: E402


class FormatMinutesTest(unittest.TestCase):
    def test_german(self):
        f = utils.format_minutes
        self.assertEqual(f(1440, "de"), "1 Tag")
        self.assertEqual(f(2880, "de"), "2 Tage")
        self.assertEqual(f(120, "de"), "2 Std.")
        self.assertEqual(f(90, "de"), "1 Std. 30 Min.")
        self.assertEqual(f(15, "de"), "15 Min.")
        self.assertEqual(f(1500, "de"), "1 Tag 1 Std.")

    def test_english(self):
        self.assertEqual(utils.format_minutes(1440, "en"), "1 day")
        self.assertEqual(utils.format_minutes(2880, "en"), "2 days")
        self.assertEqual(utils.format_minutes(30, "en"), "30 min")


if __name__ == "__main__":
    unittest.main()
