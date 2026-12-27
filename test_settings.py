"""Check signing-key configuration without starting the application."""

import os
from pathlib import Path
from runpy import run_path
from secrets import token_urlsafe
from unittest import TestCase
from unittest.mock import patch

from django.core.exceptions import ImproperlyConfigured


SETTINGS = Path(__file__).parent / "twitterclone" / "settings.py"


class SigningKeyTests(TestCase):
    def test_uses_the_configured_key(self):
        key = token_urlsafe(64)
        with patch.dict(os.environ, {"DJANGO_SECRET_KEY": key}):
            settings = run_path(str(SETTINGS))
        self.assertTrue(settings["SECRET_KEY"] == key)
        self.assertFalse(settings.get("SECRET_KEY_FALLBACKS"))

    def test_rejects_missing_or_blank_key(self):
        for value in (None, "", "   "):
            with self.subTest(value=value), patch.dict(os.environ):
                if value is None:
                    os.environ.pop("DJANGO_SECRET_KEY", None)
                else:
                    os.environ["DJANGO_SECRET_KEY"] = value
                with self.assertRaisesRegex(ImproperlyConfigured, "DJANGO_SECRET_KEY"):
                    run_path(str(SETTINGS))
