"""Check Luma layouts against the block limits and switch states of Mochy 10.6.7."""
import itertools
import json
import re
import unittest

import module


def visible(nodes, state):
    for node in nodes:
        when = node.get("when", "")
        key, eq, value = when.replace("!=", "=").lstrip("!").partition("=")
        if when and (state[key] == (value if eq else "true")) == ("!" in when):
            continue
        yield node
        yield from visible(node.get("blocks", []), state)


def switches(keys):
    for flags in itertools.product(("true", "false"), repeat=len(keys)):
        yield dict(zip(keys, flags))


class LumaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files = module.source_files(module.MODULES["luma"][0])
        cls.data = json.loads(cls.files["manifest.json"])
        cls.player = cls.data["player"]
        cls.options = {s["key"]: [opt["value"] for opt in s.get("options", [])]
                       for s in cls.data["settings"]}
        cls.defaults = {s["key"]: str(s["default"]) for s in cls.data["settings"]}

    def test_module_is_standalone(self):
        module.validate(self.files, "luma")
        self.assertIn("images/LICENSE.txt", self.files)
        self.assertNotEqual(self.data["id"], module.MODULES["cadenza"][1])
        used = {key if isinstance(key, str) else key["key"]
                for p in self.data["pages"] for b in p["blocks"]
                if b["type"] == "settings" for key in b["keys"]}
        self.assertEqual(used, set(self.options))
        for s in self.data["settings"]:
            if s["type"] == "slider":
                self.assertTrue(s["min"] <= s["default"] <= s["max"], s["key"])

    def test_parser_limits(self):
        # SkinPlayerParser starts controls, side and header one level deeper.
        def walk(blocks, level, page=False):
            self.assertLessEqual(len(blocks), 120 if page else 40)
            for block in blocks:
                if "blocks" in block:
                    self.assertLess(level, 3 if page else 4, block["type"])
                    walk(block["blocks"], level + 1, page)
        for layout in (self.player, self.player["landscape"], self.player["tablet"],
                       self.player["lyricsPage"], self.player["queuePage"],
                       self.data["lockScreen"], self.data["mini"],
                       self.data["mini"]["wide"], self.data["mini"]["beside"]):
            walk(layout["blocks"], 0)
            walk(layout.get("header", []), 1)
            self.assertLessEqual(len(layout.get("header", [])), 8)
            for key in ("controls", "side"):
                if isinstance(layout.get(key), dict):
                    walk(layout[key]["blocks"], 1)
        self.assertLessEqual(len(self.data["pages"]), 40)
        for page in self.data["pages"]:
            walk(page["blocks"], 0, True)

    def test_player_modes(self):
        keys = ("artMode", "artSize", "typeSize", "keyCap", "trackSub")
        base = dict.fromkeys(("@playing", "@lyricsPage", "@queuePage", "@liked", "@shuffle", "@repeat"), "false")
        for values in itertools.product(*(self.options[k] for k in keys)):
            state = self.defaults | base | dict(zip(keys, values))
            for view in (self.player, self.player["landscape"]):
                blocks = view["blocks"] + view["controls"]["blocks"] + view.get("side", {}).get("blocks", [])
                nodes = list(visible(blocks, state))
                for key in ("cover", "title", "progress"):
                    self.assertEqual(sum(b["type"] == key for b in nodes), 1, (key, values))
                for key in ("like", "playPause", "previous", "next", "queue", "lyrics"):
                    self.assertEqual(sum(b.get("action") == key for b in nodes), 1, (key, values))

    def test_controls_fit(self):
        for flags in switches(["@playing", "@shuffle", "@repeat", "@liked", "@lyricsPage",
                               "@queuePage", "meter", "volume"]):
            for key_cap in self.options["keyCap"]:
                self.check_strips(self.defaults | flags | {"keyCap": key_cap})

    def check_strips(self, state):
        for view in (self.player, self.player["landscape"]):
            strip = view["controls"]
            available = view["designWidth"] - 2 * strip["padding"]
            nodes = list(visible(strip["blocks"], state))
            for part in ("transport", "shortcuts"):
                group = next(n for n in nodes if n.get("part") == part)
                controls = [n for n in visible(group["blocks"], state) if "action" in n]
                self.assertEqual(len(controls), 5, (part, state))
                widths = [n["width"] if n["type"] == "box" else n["size"] for n in controls]
                total = sum(widths) + 2 * group.get("padding", 0)
                self.assertLessEqual(total, available)
                self.assertGreaterEqual(min(widths), 44)
                if part == "transport":
                    self.assertEqual(widths[:2], widths[:2:-1])
                    self.assertEqual(controls[2]["action"], "playPause")

    def test_glass_controls(self):
        for view in (self.player, self.player["landscape"]):
            nodes = view["header"] + view["blocks"] + view["controls"]["blocks"]
            for flags in switches(["@playing", "@liked"]):
                state = self.defaults | flags | dict.fromkeys(
                    ["@lyricsPage", "@queuePage", "@shuffle", "@repeat"], "false")
                active = list(visible(nodes, state))
                dock, = (n for n in active if n.get("part") == "shortcuts")
                self.assertEqual(dock["glass"]["use"], "look")
                expected = {"playPause": "pause" if flags["@playing"] == "true" else "play",
                            "like": "star-on" if flags["@liked"] == "true" else "star",
                            "close": "down", "otherMenu": "more"}
                for action, icon in expected.items():
                    button, = (n for n in active if n.get("action") == action)
                    self.assertEqual(button["glass"]["use"], "look")
                    self.assertEqual(button["width"], button["height"])
                    self.assertGreaterEqual(button["width"], 44)
                    graphic, = visible(button["blocks"], state)
                    self.assertEqual(graphic["image"], f"images/{icon}.png")
                    self.assertEqual(graphic["width"] + 2 * button["padding"], button["width"])
                    self.assertIn({"when": "!glassButtons", "glass": False, "fill": "#1AFFFFFF"},
                                  button["cases"])

    def test_glass_profiles(self):
        glass = self.data["glass"]
        shader = self.files[glass["shader"]].decode()
        self.assertLessEqual(len(shader.encode()), 64 * 1024)
        self.assertLessEqual(shader.count(".eval("), 32)
        self.assertIn("uniform shader content;", shader)
        spec = next(s for s in self.data["settings"] if s["key"] == "glassProfile")
        self.assertEqual(spec["default"], "liquid")
        self.assertEqual(self.defaults["material"], "glass")
        self.assertIn({"when": "material=glass", "shade": False}, self.data["bar"]["cases"])
        sliders = {s["key"]: s for s in self.data["settings"]}
        for name in glass["uniforms"]:
            self.assertRegex(shader, rf"uniform float {re.escape(name)};")
        for option in spec["options"]:
            if option["value"] == "manual":
                continue
            preset = option["glass"]
            self.assertTrue(0 <= preset["blur"] <= 16)
            self.assertEqual(set(preset["uniforms"]), set(glass["uniforms"]) -
                             {"miniHeight", "miniCorner"})
            for name, value in preset["uniforms"].items():
                spec = sliders[name]
                if spec["type"] == "slider":
                    self.assertTrue(spec["min"] <= value <= spec["max"])
                else:
                    self.assertIn(str(value), self.options[name])

    def test_home_mini_and_lock(self):
        home = next(p for p in self.data["pages"] if p["id"] == "home")
        for choice in self.options["featured"]:
            nodes = list(visible(home["blocks"], self.defaults | {"featured": choice}))
            banners = [n for n in nodes if n["type"] == "card"]
            self.assertEqual(len(banners), int(choice != "none"))
            for b in banners:
                self.assertTrue(b.get("search"))
        for mode in self.options["miniLayout"]:
            for state in switches(["titleOnly"]):
                nodes = list(visible(self.data["mini"]["blocks"],
                                     self.defaults | state | {"miniLayout": mode}))
                self.assertEqual(sum(n["type"] == "title" for n in nodes), 1)
                self.assertEqual(sum(n.get("action") == "playPause" for n in nodes), 1)
        for choice in self.options["lockWords"]:
            nodes = list(visible(self.data["lockScreen"]["blocks"],
                                 self.defaults | {"lockWords": choice}))
            self.assertEqual(sum(b["type"] == "title" for b in nodes), int(choice != "none"))
            self.assertEqual(sum(b["type"] == "artist" for b in nodes), int(choice == "both"))
