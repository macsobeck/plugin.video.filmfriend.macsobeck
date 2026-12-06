# SPDX-License-Identifier: GPL-2.0-only

import unittest
import xml.etree.ElementTree as ET
from pathlib import Path


class SettingsTests(unittest.TestCase):
    def test_hidden_auth_strings_allow_empty_defaults(self):
        root = Path(__file__).resolve().parents[1]
        tree = ET.parse(
            root / "plugin.video.filmfriend.macsobeck" / "resources" /
            "settings.xml")
        by_id = {
            setting.attrib["id"]: setting
            for setting in tree.findall(".//setting")
        }

        for setting_id in ("auth_schema_version", "token_expires_at"):
            setting = by_id[setting_id]
            self.assertEqual("string", setting.attrib["type"])
            self.assertEqual("false", setting.findtext("visible"))
            self.assertEqual(
                "true", setting.findtext("./constraints/allowempty"))
        self.assertNotIn("legacy_addon_migrated", by_id)

    def test_local_fork_has_independent_addon_id(self):
        root = Path(__file__).resolve().parents[1]
        addon = ET.parse(
            root / "plugin.video.filmfriend.macsobeck" /
            "addon.xml").getroot()
        settings = ET.parse(
            root / "plugin.video.filmfriend.macsobeck" / "resources" /
            "settings.xml")

        self.assertEqual(
            "plugin.video.filmfriend.macsobeck", addon.attrib["id"])
        self.assertEqual("1.4.6", addon.attrib["version"])
        self.assertEqual("macsobeck", addon.attrib["provider-name"])
        self.assertEqual(
            "https://github.com/macsobeck/plugin.video.filmfriend.macsobeck",
            addon.findtext(".//source"),
        )
        self.assertIsNone(addon.find(".//forum"))
        description = addon.findtext(
            ".//description[@lang='en_GB']", default="")
        self.assertIn("Ingo-FP-Angel", description)
        self.assertIn("Stadtbibliothek Stuttgart", description)
        self.assertEqual(
            "RunScript(plugin.video.filmfriend.macsobeck, libraryPicker)",
            settings.findtext(".//setting[@id='libraryPicker']/data"),
        )

    def test_package_has_license_and_playback_dependencies(self):
        root = Path(__file__).resolve().parents[1]
        package = root / "plugin.video.filmfriend.macsobeck"
        addon = ET.parse(package / "addon.xml").getroot()
        self.assertEqual(
            (root / "LICENSE.txt").read_bytes(),
            (package / "LICENSE.txt").read_bytes(),
        )
        self.assertEqual(
            "21.5.0",
            addon.find("./requires/import[@addon='inputstream.adaptive']")
            .get("version"),
        )
        self.assertEqual(
            "3.0.1",
            addon.find("./requires/import[@addon='xbmc.python']").get("version"),
        )
        news = addon.findall(".//news")
        self.assertEqual(1, len(news))
        self.assertEqual({}, news[0].attrib)
        self.assertTrue(news[0].text)
        self.assertLessEqual(len(news[0].text), 1500)
        icon = package / addon.findtext(".//assets/icon")
        # PNG IHDR: 512 × 512 pixels, RGB with no alpha channel.
        self.assertEqual(
            b"\x00\x00\x02\x00\x00\x00\x02\x00\x08\x02",
            icon.read_bytes()[16:26],
        )
        fanart = package / addon.findtext(".//assets/fanart")
        self.assertEqual(".jpg", fanart.suffix)
        self.assertTrue(fanart.read_bytes().startswith(b"\xff\xd8\xff"))


if __name__ == "__main__":
    unittest.main()
