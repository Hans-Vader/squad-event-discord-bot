#!/usr/bin/env python3
"""Re-fit of squads and waitlists after an organizer changed a squad size or count."""

import copy
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "bot"))

import capacity  # noqa: E402
import utils  # noqa: E402


def _ev(mode="player", normal=2, size=6, large=None, veh=0):
    ev = {"mode": mode, "infantry_squad_size": size, "max_infantry_squads": normal,
          "large_infantry_squads": {str(k): n for k, n in (large or {}).items()},
          "vehicle_squad_size": 2, "max_vehicle_squads": veh, "heli_squad_size": 1, "max_heli_squads": 0,
          "max_caster_slots": 0, "squads": {}, "player_slots_used": 0,
          "infantry_waitlist": [], "vehicle_waitlist": [], "heli_waitlist": [], "tentative": [], "declined": []}
    capacity.recalc_seats(ev)
    return ev


def _fill(ev, ua, n, start=0, t="infantry", roles=None):
    for i in range(start, start + n):
        utils._player_register(ev, ua, f"u{i}", f"P{i}", t, roles)


def _edit(ev, ua, **changes):
    before = capacity.capacity_config(ev)
    seats = dict(ua)
    ev.update(changes)
    capacity.recalc_seats(ev)
    r = utils.refit_after_edit(ev, ua, before)
    _check_consistent(ev, ua, seats, r)
    return r


def _check_consistent(ev, ua, seats, r):
    """Invariants after every re-fit: slot count, assignments, no unforced moves."""
    squads = ev["squads"].values()
    if ev["mode"] == "rep":
        assert ev["player_slots_used"] == sum(s["size"] for s in squads)
        return
    seated = {m["user_id"]: [n] for n, s in ev["squads"].items() for m in s["members"]}
    assert ua == seated, (ua, seated)
    assert ev["player_slots_used"] == len(seated)
    assert all(len(s["members"]) <= s["size"] for s in squads)
    assert not any(e[3] in ua for t in ("infantry", "vehicle", "heli") for e in ev[f"{t}_waitlist"])
    moved = {m[0] for m in r.moved}
    assert all(ua[u] == seats[u] for u in seats if u in ua and u not in moved), "seated player moved"


def _wl(ev, t="infantry"):
    return [e[3] for e in ev[f"{t}_waitlist"]]


def _team(ev, ua, sid, size, t="infantry"):
    ev["squads"][sid] = {"name": sid.upper(), "type": t, "size": size, "rep_name": "r"}
    ev["player_slots_used"] += size
    ua.setdefault(f"rep-{sid}", []).append(sid)


class PlayerRefitTests(unittest.TestCase):
    def test_player_size_up_promotes(self):
        ev, ua = _ev(normal=2), {}
        _fill(ev, ua, 14)
        r = _edit(ev, ua, infantry_squad_size=7)
        self.assertEqual([s["size"] for s in ev["squads"].values()], [7, 7])
        self.assertEqual(r.promoted, [("u12", "P12", "Infantry 1"), ("u13", "P13", "Infantry 2")])
        self.assertFalse(r.needs_confirmation)

    def test_player_size_down_reseats_when_room(self):
        ev, ua = _ev(normal=4, size=7), {}
        _fill(ev, ua, 14)
        r = _edit(ev, ua, infantry_squad_size=6)
        self.assertEqual(r.moved, [("u6", "P6", "Infantry 3"), ("u13", "P13", "Infantry 3")])
        self.assertEqual(r.waitlisted, [])
        self.assertTrue(r.needs_confirmation)

    def test_player_size_down_waitlists_at_front(self):
        ev, ua = _ev(normal=2, size=7), {}
        _fill(ev, ua, 15)
        r = _edit(ev, ua, infantry_squad_size=6)
        self.assertEqual(r.waitlisted, [("u6", "P6", "infantry"), ("u13", "P13", "infantry")])
        self.assertEqual(_wl(ev), ["u6", "u13", "u14"])
        self.assertNotIn("u6", ua)
        self.assertEqual(ev["player_slots_used"], 12)

    def test_player_count_down_removes_highest_numbered(self):
        ev, ua = _ev(normal=4), {}
        _fill(ev, ua, 20)
        r = _edit(ev, ua, max_infantry_squads=2)
        self.assertEqual(r.removed_squads, ["Infantry 3", "Infantry 4"])
        self.assertEqual(_wl(ev), [f"u{i}" for i in range(12, 20)])
        self.assertEqual(ev["player_slots_used"], 12)

    def test_player_count_up_promotes(self):
        ev, ua = _ev(normal=2), {}
        _fill(ev, ua, 15)
        r = _edit(ev, ua, max_infantry_squads=4)
        self.assertEqual([p[2] for p in r.promoted], ["Infantry 3"] * 3)
        self.assertFalse(r.needs_confirmation)

    def test_player_large_size_removed(self):
        ev, ua = _ev(normal=2, large={9: 2}), {}
        _fill(ev, ua, 21)  # Inf1, Inf2 (6) + Inf3 (9)
        r = _edit(ev, ua, large_infantry_squads={})
        self.assertEqual(r.removed_squads, ["Infantry 3"])
        self.assertEqual(len(r.waitlisted), 9)

    def test_player_merge_moves_nobody(self):
        ev, ua = _ev(normal=2, large={7: 2}), {}
        _fill(ev, ua, 19)  # Inf3 is a 7
        r = _edit(ev, ua, infantry_squad_size=7, max_infantry_squads=4, large_infantry_squads={})
        self.assertEqual([s["size"] for s in ev["squads"].values()], [7, 7, 7])
        self.assertFalse(r.needs_confirmation)

    def test_player_vehicle_to_zero(self):
        ev, ua = _ev(veh=1), {}
        _fill(ev, ua, 2, t="vehicle")
        r = _edit(ev, ua, max_vehicle_squads=0)
        self.assertEqual(r.removed_squads, ["Vehicle 1"])
        self.assertEqual(_wl(ev, "vehicle"), ["u0", "u1"])

    def test_player_size_down_reseats_displaced_squad_leader(self):  # Review Focus 4
        ev, ua = _ev(normal=4, size=7), {}
        _fill(ev, ua, 6)
        _fill(ev, ua, 1, start=6, roles=["Squad Leader"])
        r = _edit(ev, ua, infantry_squad_size=6)
        self.assertEqual(r.moved, [("u6", "P6", "Infantry 2")])

    def test_player_unrelated_edit_keeps_overfull_squad(self):
        ev, ua = _ev(normal=2, veh=1), {}
        _fill(ev, ua, 6)
        ev["squads"]["Infantry 1"]["size"] = 5                           # /admin_edit_squad shrank it
        before = capacity.capacity_config(ev)
        ev["max_vehicle_squads"] = 2
        capacity.recalc_seats(ev)
        r = utils.refit_after_edit(ev, ua, before)
        self.assertEqual(len(ev["squads"]["Infantry 1"]["members"]), 6)
        self.assertFalse(r.needs_confirmation)

    def test_player_unrelated_edit_keeps_overfull_bucket(self):
        ev, ua = _ev(normal=2, large={9: 2}, veh=1), {}
        _fill(ev, ua, 20)                                                 # Inf1, Inf2 (6) + Inf3 (9, 8 in)
        ev["squads"]["Infantry 3"]["size"] = 8                            # /admin_edit_squad: normal bucket 3 of 2
        squads, wl = copy.deepcopy(ev["squads"]), copy.deepcopy(ev["infantry_waitlist"])
        r = _edit(ev, ua, max_vehicle_squads=2)
        self.assertEqual(r, utils.RefitResult())
        self.assertEqual((ev["squads"], ev["infantry_waitlist"]), (squads, wl))

    def test_player_noop_edit_is_idempotent(self):
        ev, ua = _ev(normal=2), {}
        _fill(ev, ua, 14)
        snap = copy.deepcopy((ev, ua))
        self.assertEqual(_edit(ev, ua), utils.RefitResult())
        self.assertEqual((ev, ua), snap)


class RepRefitTests(unittest.TestCase):
    def test_rep_count_down_newest_to_waitlist_front(self):
        ev, ua = _ev("rep", normal=4), {}
        for s in "abcd":
            _team(ev, ua, s, 6)
        ev["infantry_waitlist"] = [("W", "infantry", 6, "w", "r")]
        r = _edit(ev, ua, max_infantry_squads=2)
        self.assertEqual(list(ev["squads"]), ["a", "b"])
        self.assertEqual(_wl(ev), ["c", "d", "w"])
        self.assertEqual(r.waitlisted, [("c", "C", "infantry"), ("d", "D", "infantry")])
        self.assertIn("c", ua["rep-c"])
        self.assertEqual(ev["player_slots_used"], 12)

    def test_rep_count_up_promotes(self):
        ev, ua = _ev("rep", normal=2), {}
        for s in "ab":
            _team(ev, ua, s, 6)
        ev["infantry_waitlist"] = [("C", "infantry", 6, "c", "r"), ("D", "infantry", 6, "d", "r")]
        r = _edit(ev, ua, max_infantry_squads=4)
        self.assertEqual(r.promoted, [("C", "c", 6), ("D", "d", 6)])

    def test_rep_size_change_resizes_and_moves_nobody(self):
        ev, ua = _ev("rep", normal=2), {}
        _team(ev, ua, "a", 6)
        _team(ev, ua, "x", 8)  # x: admin-edited exception
        ev["infantry_waitlist"] = [("W", "infantry", 6, "w", "r")]
        r = _edit(ev, ua, infantry_squad_size=7)
        self.assertEqual((ev["squads"]["a"]["size"], ev["squads"]["x"]["size"]), (7, 8))
        self.assertEqual(ev["infantry_waitlist"][0][2], 7)
        self.assertEqual(ev["player_slots_used"], 15)
        self.assertFalse(r.needs_confirmation)

    def test_rep_removed_large_size_waits_until_readded(self):
        ev, ua = _ev("rep", normal=4, large={9: 2}), {}
        _team(ev, ua, "a", 6)
        _team(ev, ua, "n", 9)
        _team(ev, ua, "m", 9)
        r = _edit(ev, ua, large_infantry_squads={})
        self.assertEqual(_wl(ev), ["n", "m"])
        self.assertEqual(r.promoted, [])
        r = _edit(ev, ua, large_infantry_squads={"9": 2})
        self.assertEqual(r.promoted, [("N", "n", 9), ("M", "m", 9)])

    def test_rep_large_resize(self):
        ev, ua = _ev("rep", normal=2, large={7: 2}), {}
        _team(ev, ua, "s", 7)
        r = _edit(ev, ua, large_infantry_squads={"8": 2})
        self.assertEqual(ev["squads"]["s"]["size"], 8)
        self.assertFalse(r.needs_confirmation)

    def test_rep_unrelated_edit_keeps_overfull_bucket(self):
        ev, ua = _ev("rep", normal=2, large={9: 2}), {}
        for sid, size in (("a", 6), ("b", 6), ("n", 8)):                 # n: a 9 set to 8 → normal bucket 3 of 2
            _team(ev, ua, sid, size)
        ev["infantry_waitlist"] = [("W", "infantry", 6, "w", "r")]
        squads, wl = copy.deepcopy(ev["squads"]), copy.deepcopy(ev["infantry_waitlist"])
        r = _edit(ev, ua, max_heli_squads=2)
        self.assertEqual(r, utils.RefitResult())
        self.assertEqual((ev["squads"], ev["infantry_waitlist"]), (squads, wl))

    def test_rep_noop_edit_is_idempotent(self):
        ev, ua = _ev("rep", normal=2, large={9: 2}), {}
        for sid, size in (("a", 6), ("b", 6), ("n", 9)):
            _team(ev, ua, sid, size)
        ev["infantry_waitlist"] = [("W", "infantry", 6, "w", "r")]
        snap = copy.deepcopy((ev, ua))
        self.assertEqual(_edit(ev, ua), utils.RefitResult())
        self.assertEqual((ev, ua), snap)

    def test_rep_paired_resize_shrink_trims_newest(self):
        ev, ua = _ev("rep", normal=2, large={7: 4}), {}
        for s in "abcd":
            _team(ev, ua, s, 7)
        r = _edit(ev, ua, large_infantry_squads={"8": 2})
        self.assertEqual({k: v["size"] for k, v in ev["squads"].items()}, {"a": 8, "b": 8})
        self.assertEqual(ev["infantry_waitlist"], [("C", "infantry", 8, "c", "r"), ("D", "infantry", 8, "d", "r")])
        self.assertEqual(r.waitlisted, [("c", "C", "infantry"), ("d", "D", "infantry")])
        self.assertEqual(ev["player_slots_used"], 16)

    def test_rep_chained_large_resize_applies_once(self):
        ev, ua = _ev("rep", normal=2, large={7: 2, 8: 2}), {}
        for sid, size in (("s", 7), ("u", 7), ("t", 8)):
            _team(ev, ua, sid, size)
        ev["infantry_waitlist"] = [("W", "infantry", 7, "w", "r")]       # 7-bucket full
        r = _edit(ev, ua, large_infantry_squads={"8": 2, "9": 2})
        self.assertEqual([s["size"] for s in ev["squads"].values()], [8, 8, 9])
        self.assertEqual(ev["infantry_waitlist"][0][2], 8)                # 8-bucket full: still waits
        self.assertFalse(r.needs_confirmation)


class EmbedAfterRefitTests(unittest.TestCase):
    def _fields(self, ev):
        ev.update(name="x", date="01.01.2099", time="20:00")
        return [f.value for f in utils.format_event_details(ev, "en").fields]

    def test_zeroed_vehicle_keeps_waitlist_visible_rep(self):
        ev, ua = _ev(mode="rep", veh=1), {}
        _team(ev, ua, "v1", 2, t="vehicle")
        _edit(ev, ua, max_vehicle_squads=0)
        self.assertTrue(any("V1" in v for v in self._fields(ev)))

    def test_zeroed_vehicle_keeps_waitlist_visible_player(self):
        ev, ua = _ev(veh=1), {}
        _fill(ev, ua, 2, t="vehicle")
        _edit(ev, ua, max_vehicle_squads=0)
        fields = self._fields(ev)
        self.assertTrue(any("P0" in v and "P1" in v for v in fields))

    def test_empty_zero_type_stays_hidden(self):
        ev = _ev(veh=0)
        self.assertFalse(any("Vehicle" in f.name + f.value for f in utils.format_event_details(
            {**ev, "name": "x", "date": "01.01.2099", "time": "20:00"}, "en").fields))


if __name__ == "__main__":
    unittest.main()
