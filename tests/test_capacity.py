#!/usr/bin/env python3
"""Unit tests for the pure capacity model (bot/capacity.py)."""

import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "bot"))

import capacity  # noqa: E402

DEFAULTS = {"infantry_squad_size": 6, "max_infantry_squads": 14, "large_infantry_squads": {},
            "vehicle_squad_size": 2, "max_vehicle_squads": 6,
            "heli_squad_size": 1, "max_heli_squads": 2, "max_caster_slots": 2}


class CapacityTests(unittest.TestCase):
    def test_seats_defaults(self):
        ev = dict(DEFAULTS)
        capacity.recalc_seats(ev)
        self.assertEqual((ev["max_player_slots"], ev["server_max_players"]), (98, 100))

    def test_seats_with_large(self):
        ev = dict(DEFAULTS, large_infantry_squads={"9": 2})
        capacity.recalc_seats(ev)
        self.assertEqual((ev["max_player_slots"], ev["server_max_players"]), (116, 118))

    def test_buckets_order_and_bucket_of(self):
        cfg = dict(DEFAULTS, large_infantry_squads={"9": 2, "7": 2})
        self.assertEqual(list(capacity.infantry_buckets(cfg).items()), [(6, 14), (7, 2), (9, 2)])
        self.assertEqual(capacity.infantry_bucket_of(cfg, 9), 9)
        self.assertEqual(capacity.infantry_bucket_of(cfg, 8), 6)  # deviating -> normal
        self.assertEqual(capacity.infantry_bucket_of(cfg, 6), 6)

    def test_large_squads_drops_zero_counts(self):
        self.assertEqual(capacity.large_squads({"large_infantry_squads": {"7": 0, "9": 2}}), {9: 2})
        self.assertEqual(capacity.large_squads({}), {})
        self.assertEqual(capacity.large_squads({"large_infantry_squads": None}), {})

    def test_large_squads_survives_json_round_trip(self):
        raw = json.loads(json.dumps({"large_infantry_squads": {9: 2}}))
        self.assertEqual(capacity.large_squads(raw), {9: 2})

    def test_legacy_count(self):
        legacy = {"server_max_players": 100, "max_caster_slots": 2, "max_vehicle_squads": 6,
                  "vehicle_squad_size": 2, "max_heli_squads": 2, "heli_squad_size": 1,
                  "infantry_squad_size": 6}
        self.assertEqual(capacity.legacy_infantry_squad_count(legacy), 14)
        self.assertEqual(capacity.legacy_infantry_squad_count(
            dict(legacy, max_caster_slots=6, max_vehicle_squads=0, max_heli_squads=0)), 14)  # 15 -> even
        self.assertEqual(capacity.legacy_infantry_squad_count(
            dict(legacy, server_max_players=8, max_caster_slots=0, max_vehicle_squads=0,
                 max_heli_squads=0)), 1)
        self.assertEqual(capacity.legacy_infantry_squad_count({}), 14)
        self.assertEqual(capacity.legacy_infantry_squad_count(
            dict(legacy, server_max_players=0)), 0)  # negative -> 0
        self.assertEqual(capacity.legacy_infantry_squad_count(dict(legacy, infantry_squad_size=0)), 0)

    def test_parse_and_format(self):
        self.assertEqual(capacity.parse_large_squads("7:2, 9:2"), {7: 2, 9: 2})
        self.assertEqual(capacity.parse_large_squads("9:2 7:2"), {7: 2, 9: 2})
        for empty in ("", "leer", "EMPTY", "none"):
            self.assertEqual(capacity.parse_large_squads(empty), {})
        for bad in ("7x2", "7:", "a:2", "7:2, 7:4"):
            self.assertIsNone(capacity.parse_large_squads(bad))
        self.assertEqual(capacity.format_large_squads({9: 2, 7: 2}), "7:2, 9:2")
        self.assertEqual(capacity.format_large_squads({}), "")

    def test_large_squads_error(self):
        self.assertEqual(capacity.large_squads_error({6: 2}, 6), "edit.large_squads_size_invalid")
        self.assertEqual(capacity.large_squads_error({10: 2}, 6), "edit.large_squads_size_invalid")
        self.assertEqual(capacity.large_squads_error({9: 3}, 6), "edit.large_squads_count_odd")
        self.assertEqual(capacity.large_squads_error({9: 0}, 6), "edit.large_squads_count_odd")
        self.assertIsNone(capacity.large_squads_error({7: 2, 9: 4}, 6))

    def test_size_changes(self):
        def cfg(**o):
            return capacity.capacity_config(dict(DEFAULTS, **o))
        self.assertEqual(capacity.size_changes(cfg(), cfg(infantry_squad_size=7)), {("infantry", 6): 7})
        self.assertEqual(capacity.size_changes(  # merge into normal
            cfg(large_infantry_squads={"7": 2, "9": 2}),
            cfg(infantry_squad_size=7, max_infantry_squads=16, large_infantry_squads={"9": 2})),
            {("infantry", 6): 7, ("infantry", 7): 7})
        self.assertEqual(capacity.size_changes(  # resize, same number of sizes
            cfg(large_infantry_squads={"7": 2, "9": 2}), cfg(large_infantry_squads={"8": 2, "9": 2})),
            {("infantry", 7): 8})
        self.assertEqual(capacity.size_changes(  # chained pairs
            cfg(large_infantry_squads={"7": 2, "8": 2}), cfg(large_infantry_squads={"8": 2, "9": 2})),
            {("infantry", 7): 8, ("infantry", 8): 9})
        self.assertEqual(capacity.size_changes(  # removal
            cfg(large_infantry_squads={"7": 2, "9": 2}), cfg(large_infantry_squads={"9": 2})),
            {("infantry", 7): None})
        self.assertEqual(capacity.size_changes(cfg(), cfg(vehicle_squad_size=3)), {("vehicle", 2): 3})
        self.assertEqual(capacity.size_changes(cfg(), cfg(max_infantry_squads=10)), {})

    def test_capacity_config_defaults_for_partial_event(self):
        self.assertEqual(capacity.capacity_config({}), {
            "max_infantry_squads": 0, "large_infantry_squads": {}, "infantry_squad_size": 6,
            "vehicle_squad_size": 2, "heli_squad_size": 1, "max_vehicle_squads": 0,
            "max_heli_squads": 0, "max_caster_slots": 0})
        self.assertEqual(capacity.size_changes(
            capacity.capacity_config({}), capacity.capacity_config({"infantry_squad_size": 7})),
            {("infantry", 6): 7})

    def test_format_infantry_layout(self):
        self.assertEqual(capacity.format_infantry_layout(DEFAULTS), "14 × 6")
        self.assertEqual(capacity.format_infantry_layout(
            dict(DEFAULTS, max_infantry_squads=12, large_infantry_squads={"9": 2, "7": 2})),
            "12 × 6 + 2 × 7 + 2 × 9")


if __name__ == "__main__":
    unittest.main()
