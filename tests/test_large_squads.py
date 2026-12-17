#!/usr/bin/env python3
"""Large infantry squads: per-bucket registration, waitlist promotion, player layout, wizard sizes."""

import asyncio
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "bot"))

import bot  # noqa: E402
import capacity  # noqa: E402
import utils  # noqa: E402


def _rep(normal=10, large=None, used=0, **o):
    ev = {"mode": "rep", "infantry_squad_size": 6, "max_infantry_squads": normal,
          "large_infantry_squads": {str(k): n for k, n in (large or {}).items()},
          "vehicle_squad_size": 2, "max_vehicle_squads": 1, "heli_squad_size": 1, "max_heli_squads": 0,
          "max_caster_slots": 0, "squads": {}, "player_slots_used": used,
          "infantry_waitlist": [], "vehicle_waitlist": [], "heli_waitlist": []}
    ev.update(o)
    capacity.recalc_seats(ev)
    return ev


def _team(ev, sid, size, t="infantry"):
    ev["squads"][sid] = {"name": sid.upper(), "type": t, "size": size, "rep_name": "r"}
    ev["player_slots_used"] += size


class LargeSquadTests(unittest.TestCase):
    def test_size_options_per_bucket(self):
        ev = _rep(large={9: 2, 7: 2})
        _team(ev, "a", 6)
        _team(ev, "b", 6)
        _team(ev, "c", 9)
        self.assertEqual(utils.infantry_size_options(ev), [(6, 8), (7, 2), (9, 1)])

    def test_deviating_registered_size_counts_as_normal(self):
        ev = _rep(normal=2)
        _team(ev, "a", 6)
        _team(ev, "x", 8)
        self.assertEqual(utils.infantry_size_options(ev), [(6, 0)])

    def test_rep_seat_decision(self):
        ev = _rep(large={9: 2})
        self.assertEqual(bot._rep_seat_decision(ev, "infantry", None), ("register", 6))
        self.assertEqual(bot._rep_seat_decision(ev, "infantry", 6), ("register", 6))
        self.assertEqual(bot._rep_seat_decision(ev, "infantry", 9), ("register", 9))
        self.assertEqual(bot._rep_seat_decision(ev, "infantry", 8), ("size_unavailable", 0))
        _team(ev, "n1", 9)
        _team(ev, "n2", 9)
        self.assertEqual(bot._rep_seat_decision(ev, "infantry", 9), ("waitlist_full", 9))
        _team(ev, "v1", 2, "vehicle")
        self.assertEqual(bot._rep_seat_decision(ev, "vehicle", None), ("waitlist_full", 2))
        ev["player_slots_used"] = ev["max_player_slots"] - 5
        self.assertEqual(bot._rep_seat_decision(ev, "infantry", None), ("waitlist_seats", 6))

    def test_promote_rep_waitlist_is_bucket_aware(self):
        ev = _rep(normal=4, large={9: 2})
        _team(ev, "n1", 9)
        _team(ev, "n2", 9)
        ev["infantry_waitlist"] = [("A", "infantry", 9, "a", "r"), ("X", "infantry", 8, "x", "r"),
                                   ("B", "infantry", 6, "b", "r")]
        self.assertEqual(utils._promote_rep_waitlist(ev), [("B", "b", 6)])
        self.assertEqual([e[3] for e in ev["infantry_waitlist"]], ["a", "x"])  # 9 full, 8 has no bucket
        self.assertEqual(ev["player_slots_used"], 24)

    def test_promote_rep_waitlist_legacy_entry_without_rep_name(self):
        ev = _rep()
        ev["infantry_waitlist"] = [["A", "infantry", 6, "a"]]
        self.assertEqual(utils._promote_rep_waitlist(ev), [("A", "a", 6)])
        self.assertNotIn("rep_name", ev["squads"]["a"])

    def test_player_mode_fills_normal_then_large(self):
        ev = _rep(normal=2, large={9: 2}, mode="player", max_vehicle_squads=0)
        ua = {}
        for i in range(31):
            utils._player_register(ev, ua, f"u{i}", f"P{i}", "infantry")
        sizes = [s["size"] for s in ev["squads"].values()]
        self.assertEqual(sizes, [6, 6, 9, 9])
        self.assertEqual(len(ev["infantry_waitlist"]), 1)

    def test_wizard_sizes(self):
        self.assertEqual(bot._large_squad_wizard_sizes(6), [7, 8, 9])
        self.assertEqual(bot._large_squad_wizard_sizes(4), [6, 7, 8, 9])
        self.assertEqual(bot._large_squad_wizard_sizes(9), [])

    def test_wizard_view_layout_and_defaults(self):
        async def build():
            ev = _rep(large={9: 2})
            return bot.WizardLargeSquadsView(1, 2, ev, {}, {}, None)
        view = asyncio.run(build())
        selects = [c for c in view.children if hasattr(c, "options")]
        self.assertEqual([c.row for c in selects], [0, 1, 2])  # sizes 7, 8, 9
        self.assertTrue(all(len(c.options) == 13 for c in selects))
        self.assertEqual([o.value for o in selects[2].options if o.default], ["2"])
        self.assertEqual({c.row for c in view.children if c not in selects}, {4})

    def test_wizard_view_player_mode_offers_every_count(self):
        async def build():
            return bot.WizardLargeSquadsView(1, 2, _rep(mode="player"), {}, {}, None)
        selects = [c for c in asyncio.run(build()).children if hasattr(c, "options")]
        self.assertTrue(all([o.value for o in c.options] == [str(n) for n in range(25)] for c in selects))
        self.assertEqual(selects[0].options[3].label, "3 squads")

    def test_event_header_shows_each_bucket(self):
        ev = _rep(normal=4, large={9: 2}, name="x", date="01.01.2099", time="20:00")
        _team(ev, "a", 6)
        embed = utils.format_event_details(ev, "en")
        header = next(f.name for f in embed.fields if f.name.startswith("__⚔️"))
        self.assertEqual(header, "__⚔️ INFANTRY · 1/6 · (1/4) 👥 6 | (0/2) 👥 9__")

    def test_long_squad_list_splits_into_fields_under_cap(self):
        ev = _rep(normal=40, name="x", date="01.01.2099", time="20:00")
        for i in range(40):
            _team(ev, f"s{i:02d}" + "x" * 30, 6)
        fields = utils.format_event_details(ev, "en").fields
        start = next(i for i, f in enumerate(fields) if f.name.startswith("__⚔️ INFANTRY · 40/40"))
        end = next(i for i, f in enumerate(fields) if f.name.startswith("__🛺"))
        squad_values = [f.value for f in fields[start:end]]
        self.assertGreater(len(squad_values), 1)
        self.assertTrue(all(f.name == "\u200b" for f in fields[start + 1:end]))
        self.assertTrue(all(len(v) <= 1024 for v in squad_values))
        joined = "\n".join(squad_values)
        self.assertTrue(all(f"S{i:02d}" in joined for i in range(40)))

    def test_gap_and_underlined_squad_headers_only_with_several_squads(self):
        def value(n):
            ev = _rep(mode="player", name="x", date="01.01.2099", time="20:00")
            for i in range(1, n + 1):
                ev["squads"][f"Infantry {i}"] = {"name": f"Infantry {i}", "type": "infantry",
                                                 "size": 6, "members": []}
            return next(f.value for f in utils.format_event_details(ev, "en").fields
                        if f.name.startswith("__⚔️"))
        self.assertTrue(value(1).startswith("**Infantry 1** (👥 0/6):"))
        self.assertTrue(value(2).startswith("\u200b\n__**Infantry 1** (👥 0/6):__"))

    def test_squad_type_options_sized_only_in_rep_mode(self):
        rep = _rep(large={9: 2}, max_heli_squads=1)
        self.assertEqual([o.value for o in bot._squad_type_options(rep, "en")],
                         ["infantry", "infantry:9", "vehicle", "heli"])
        player = _rep(large={9: 2}, max_heli_squads=1, mode="player")
        self.assertEqual([o.value for o in bot._squad_type_options(player, "en")],
                         ["infantry", "vehicle", "heli"])


if __name__ == "__main__":
    unittest.main()
