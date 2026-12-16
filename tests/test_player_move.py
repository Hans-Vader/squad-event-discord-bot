#!/usr/bin/env python3
"""Unit tests for `_player_move` (admin "Edit squads", player mode).

Moves one squad member into another squad of the same type, or swaps with a
member of a full target squad. No compaction, no SL rebalance afterwards; an
emptied source squad is deleted.
"""

import os
import sys
import types
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "bot"))


class _AttrStub(types.ModuleType):
    def __getattr__(self, name):
        placeholder = type(name, (), {})
        setattr(self, name, placeholder)
        return placeholder


try:
    import discord  # noqa: F401
except ImportError:
    sys.modules["discord"] = _AttrStub("discord")
try:
    import dotenv  # noqa: F401
except ImportError:
    dotenv_stub = types.ModuleType("dotenv")
    dotenv_stub.load_dotenv = lambda *a, **kw: None
    sys.modules["dotenv"] = dotenv_stub

import utils  # noqa: E402


def _m(uid, name, roles=None):
    d = {"user_id": uid, "name": name}
    if roles is not None:
        d["roles"] = roles
    return d


def _event(squads):
    return {
        "mode": "player",
        "squads": squads,
        "infantry_squad_size": 6,
        "vehicle_squad_size": 2,
        "heli_squad_size": 1,
        "infantry_waitlist": [],
        "vehicle_waitlist": [],
        "heli_waitlist": [],
    }


def _ua(squads):
    """Derive a user_assignments map from the squad layout."""
    ua = {}
    for name, data in squads.items():
        for m in data["members"]:
            ua.setdefault(m["user_id"], []).append(name)
    return ua

import copy  # noqa: E402


def _fixture():
    squads = {
        "Infantry 1": {"type": "infantry", "size": 6, "members": [
            _m("u1", "U1", ["Squad Leader"]), _m("u2", "U2"), _m("u3", "U3"),
            _m("u4", "U4"), _m("u5", "U5"), _m("u6", "U6")]},
        "Infantry 2": {"type": "infantry", "size": 6, "members": [
            _m("u7", "U7"), _m("u8", "U8")]},
        "Vehicle 1": {"type": "vehicle", "size": 2, "members": [_m("v1", "V1")]},
    }
    return _event(squads), _ua(squads)


def _uids(event, squad):
    return [m["user_id"] for m in event["squads"][squad]["members"]]


class PlayerMoveTests(unittest.TestCase):
    def test_move_into_free_seat(self):
        event, ua = _fixture()
        self.assertEqual(utils._player_move(event, ua, "u1", "Infantry 2"), "moved")
        # Inserted at the FRONT, so later compaction (which pops from the end of
        # the last squad) doesn't pull the moved player straight back.
        moved = event["squads"]["Infantry 2"]["members"][0]
        self.assertEqual(moved["user_id"], "u1")
        self.assertEqual(moved["roles"], ["Squad Leader"])
        self.assertEqual(ua["u1"], ["Infantry 2"])
        self.assertEqual(len(event["squads"]["Infantry 1"]["members"]), 5)

    def test_swap_into_full_squad(self):
        event, ua = _fixture()
        self.assertEqual(
            utils._player_move(event, ua, "u7", "Infantry 1", swap_uid="u2"), "swapped")
        self.assertIn("u7", _uids(event, "Infantry 1"))
        self.assertIn("u2", _uids(event, "Infantry 2"))
        self.assertEqual(ua["u7"], ["Infantry 1"])
        self.assertEqual(ua["u2"], ["Infantry 2"])
        self.assertEqual(len(event["squads"]["Infantry 1"]["members"]), 6)
        self.assertEqual(len(event["squads"]["Infantry 2"]["members"]), 2)

    def test_full_target_without_swap_rejected(self):
        event, ua = _fixture()
        before, ua_before = copy.deepcopy(event), copy.deepcopy(ua)
        self.assertEqual(utils._player_move(event, ua, "u7", "Infantry 1"), "target_full")
        self.assertEqual(event, before)
        self.assertEqual(ua, ua_before)

    def test_swap_partner_not_in_target_rejected(self):
        event, ua = _fixture()
        self.assertEqual(
            utils._player_move(event, ua, "u7", "Infantry 1", swap_uid="u8"),
            "swap_not_in_target")

    def test_type_mismatch_rejected(self):
        event, ua = _fixture()
        self.assertEqual(utils._player_move(event, ua, "u1", "Vehicle 1"), "type_mismatch")

    def test_same_squad_and_unknown(self):
        event, ua = _fixture()
        self.assertEqual(utils._player_move(event, ua, "u1", "Infantry 1"), "same_squad")
        self.assertEqual(utils._player_move(event, ua, "nobody", "Infantry 2"), "not_registered")
        self.assertEqual(utils._player_move(event, ua, "u1", "Infantry 9"), "no_target")

    def test_emptied_source_squad_deleted(self):
        event, ua = _fixture()
        # Free two seats in Infantry 1, then empty Infantry 2 into it.
        event["squads"]["Infantry 1"]["members"] = event["squads"]["Infantry 1"]["members"][:4]
        del ua["u5"], ua["u6"]
        self.assertEqual(utils._player_move(event, ua, "u7", "Infantry 1"), "moved")
        self.assertIn("Infantry 2", event["squads"])  # u8 still there
        self.assertEqual(utils._player_move(event, ua, "u8", "Infantry 1"), "moved")
        self.assertNotIn("Infantry 2", event["squads"])

    def test_emptied_middle_squad_kept(self):
        # Deleting a middle squad would break the don't-waste capacity layout
        # (_try_place_player sizes new squads by their index).
        event, ua = _fixture()
        event["squads"]["Infantry 3"] = {"type": "infantry", "size": 6, "members": [_m("u9", "U9")]}
        ua["u9"] = ["Infantry 3"]
        utils._player_move(event, ua, "u7", "Infantry 3")
        utils._player_move(event, ua, "u8", "Infantry 3")
        self.assertEqual(event["squads"]["Infantry 2"]["members"], [])

    def test_moved_player_survives_manual_consolidation(self):
        squads = {
            "Infantry 1": {"type": "infantry", "size": 6, "members": [_m(f"p{i}", f"P{i}") for i in range(6)]},
            "Infantry 2": {"type": "infantry", "size": 6, "members": [_m(f"p{i}", f"P{i}") for i in range(6, 12)]},
            "Infantry 3": {"type": "infantry", "size": 6, "members": [_m(f"p{i}", f"P{i}") for i in range(12, 16)]},
        }
        event, ua = _event(squads), _ua(squads)
        self.assertEqual(utils._player_move(event, ua, "p0", "Infantry 3"), "moved")
        utils.consolidate_all_player_squads(event, ua)
        self.assertEqual(ua["p0"], ["Infantry 3"])
        self.assertEqual(ua["p15"], ["Infantry 1"])

    def test_int_user_id_accepted(self):
        event, ua = _fixture()
        event["squads"]["Infantry 2"]["members"].append(_m("123", "Num"))
        ua["123"] = ["Infantry 2"]
        self.assertEqual(utils._player_move(event, ua, 123, "Infantry 1", swap_uid=2), "swap_not_in_target")
        self.assertEqual(utils._player_move(event, ua, 123, "Infantry 1", swap_uid="u3"), "swapped")

    def test_no_compaction_or_sl_rebalance(self):
        event, ua = _fixture()
        utils._player_move(event, ua, "u1", "Infantry 2")
        self.assertEqual(_uids(event, "Infantry 1"), ["u2", "u3", "u4", "u5", "u6"])
        self.assertFalse(utils._squad_has_sl(event["squads"]["Infantry 1"]))



def _squads_after_edit():
    """Infantry 1 (4/6) + Infantry 2 (4/6), arranged by an organizer move."""
    squads = {
        "Infantry 1": {"type": "infantry", "size": 6, "members": [
            _m("s1", "S1", ["Squad Leader"]), _m("s2", "S2", ["Squad Leader"]),
            _m("a", "A"), _m("b", "B"), _m("c", "C"), _m("d", "D")]},
        "Infantry 2": {"type": "infantry", "size": 6, "members": [
            _m("s3", "S3", ["Squad Leader"]), _m("e", "E")]},
    }
    event, ua = _event(squads), _ua(squads)
    event["max_player_slots"] = 50
    event["player_slots_used"] = 8
    for uid in ("c", "d"):
        assert utils._player_move(event, ua, uid, "Infantry 2") == "moved"
    return event, ua


class AfterEditTests(unittest.TestCase):
    """Once an organizer hand-placed players, the bot moves nobody on its own."""

    def _layout(self, event):
        return {n: [m["user_id"] for m in s["members"]] for n, s in event["squads"].items()}

    def test_register_then_unregister_moves_nobody(self):
        # The reported case: 4/6 + 4/6, someone signs up and right away out again.
        event, ua = _squads_after_edit()
        before = self._layout(event)
        self.assertEqual(utils._player_register(event, ua, "x", "X", "infantry"),
                         ("Infantry 1", "registered"))
        utils._player_unregister(event, ua, "x")
        self.assertEqual(self._layout(event), before)

    def test_unregister_after_edit_skips_sl_rebalance(self):
        event, ua = _squads_after_edit()
        utils._player_unregister(event, ua, "s3")  # Infantry 2 loses its only SL
        self.assertEqual(ua["s2"], ["Infantry 1"])  # spare SL is NOT pulled over
        self.assertFalse(utils._squad_has_sl(event["squads"]["Infantry 2"]))

    def test_unregister_after_edit_still_drops_trailing_empty_squad(self):
        event, ua = _squads_after_edit()
        for uid in ("s3", "e", "c", "d"):
            utils._player_unregister(event, ua, uid)
        self.assertNotIn("Infantry 2", event["squads"])
        self.assertEqual(self._layout(event)["Infantry 1"], ["s1", "s2", "a", "b"])

    def test_event_start_consolidation_skipped_after_edit(self):
        event, ua = _squads_after_edit()
        before = self._layout(event)
        self.assertEqual(utils.consolidate_all_player_squads(event, ua, auto=True), 0)
        self.assertEqual(self._layout(event), before)

    def test_manual_consolidation_still_packs_after_edit(self):
        event, ua = _squads_after_edit()
        utils.consolidate_all_player_squads(event, ua)
        self.assertEqual(len(event["squads"]["Infantry 1"]["members"]), 6)

    def test_without_edit_register_then_unregister_moves_nobody(self):
        # Reported: 4/6 + 5/6 without the squads_edited flag (e.g. edited
        # before the flag existed) — a sign-up + sign-off pulled b4, b3 over.
        squads = {
            "Infantry 1": {"type": "infantry", "size": 6, "members": [_m(f"a{i}", "A") for i in range(4)]},
            "Infantry 2": {"type": "infantry", "size": 6, "members": [_m(f"b{i}", "B") for i in range(5)]},
        }
        event, ua = _event(squads), _ua(squads)
        before = self._layout(event)
        utils._player_register(event, ua, "x", "X", "infantry")
        utils._player_unregister(event, ua, "x")
        self.assertEqual(self._layout(event), before)

    def test_without_edit_unregister_leaves_gap_for_next_signup(self):
        squads = {
            "Infantry 1": {"type": "infantry", "size": 6, "members": [_m(f"p{i}", "P") for i in range(6)]},
            "Infantry 2": {"type": "infantry", "size": 6, "members": [_m("q1", "Q1"), _m("q2", "Q2")]},
        }
        event, ua = _event(squads), _ua(squads)
        event["max_player_slots"] = 50
        utils._player_unregister(event, ua, "p0")
        self.assertEqual(ua["q2"], ["Infantry 2"])  # nobody pulled over
        self.assertEqual(utils._player_register(event, ua, "n", "N", "infantry"),
                         ("Infantry 1", "registered"))  # the gap gets the next sign-up


if __name__ == "__main__":
    unittest.main()
