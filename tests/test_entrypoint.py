# SPDX-License-Identifier: GPL-2.0-only

import runpy
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

ADDON_DIR = Path(__file__).resolve().parents[1] / "plugin.video.filmfriend.macsobeck"
sys.path.insert(0, str(ADDON_DIR))


class EntrypointTests(unittest.TestCase):
    def test_default_routes_settings_and_video_browser(self):
        mediathek = types.ModuleType("resources.lib.external.libmediathek4")
        mediathek.lm4 = type("FakeMediathek", (), {"action": Mock()})
        mediathek.lm4.__init__ = lambda self: setattr(self, "modes", {})
        jsonparser = types.ModuleType("resources.lib.jsonparser")
        login = types.ModuleType("resources.lib.login")
        login.pick = Mock()
        modules = {module.__name__: module for module in (mediathek, jsonparser, login)}

        with patch.dict(sys.modules, modules):
            with patch.object(sys, "argv", ["default.py", "libraryPicker"]):
                runpy.run_path(str(ADDON_DIR / "default.py"), run_name="__main__")
            login.pick.assert_called_once_with()
            mediathek.lm4.action.assert_not_called()

            with patch.object(sys, "argv", ["plugin://filmfriend/", "42", ""]):
                runpy.run_path(str(ADDON_DIR / "default.py"), run_name="__main__")
            mediathek.lm4.action.assert_called_once_with()
            login.pick.assert_called_once_with()
