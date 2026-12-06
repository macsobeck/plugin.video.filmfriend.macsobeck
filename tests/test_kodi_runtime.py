# SPDX-License-Identifier: GPL-2.0-only

import importlib.util
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

ADDON_DIR = Path(__file__).resolve().parents[1] / "plugin.video.filmfriend.macsobeck"
sys.path.insert(0, str(ADDON_DIR))


class KodiRuntimeTests(unittest.TestCase):
    def test_build_only_opens_current_addon_and_preserves_its_tokens(self):
        for values in ({}, {"access_token": "stored", "refresh_token": "refresh"}):
            with self.subTest(signed_in=bool(values)):
                self._check_runtime(values)

    def _check_runtime(self, values):
        addon = Mock()
        addon.getAddonInfo.side_effect = {
            "id": "plugin.video.filmfriend.macsobeck",
            "profile": "special://profile/addon_data/plugin.video.filmfriend.macsobeck/",
        }.__getitem__
        addon.getSetting.side_effect = lambda key: values.get(key, "")
        modules = {}
        for name in ("requests", "xbmc", "xbmcaddon", "xbmcvfs"):
            modules[name] = types.ModuleType(name)
        modules["requests"].Session = Mock()
        for value, name in enumerate(("LOGDEBUG", "LOGINFO", "LOGWARNING", "LOGERROR")):
            setattr(modules["xbmc"], name, value)
        modules["xbmcaddon"].Addon = Mock(return_value=addon)
        modules["xbmcvfs"].translatePath = Mock(return_value="/kodi/current-profile")

        with patch.dict(sys.modules, modules):
            spec = importlib.util.spec_from_file_location(
                "_test_kodi_runtime", ADDON_DIR / "resources/lib/kodi_runtime.py")
            runtime = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(runtime)
            with patch.object(runtime.os, "makedirs") as makedirs:
                settings, *_ = runtime.build_runtime()

            modules["xbmcaddon"].Addon.assert_called_once_with()
            addon.getSetting.assert_not_called()
            addon.setSetting.assert_not_called()
            makedirs.assert_called_once_with("/kodi/current-profile", exist_ok=True)
            self.assertEqual(values.get("access_token", ""), settings.get("access_token"))
            self.assertEqual(values.get("refresh_token", ""), settings.get("refresh_token"))


if __name__ == "__main__":
    unittest.main()
