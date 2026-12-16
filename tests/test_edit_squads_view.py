#!/usr/bin/env python3
"""Admin "Edit squads" view (player mode): button wiring, the two-page picker,
swap select for full targets, and a full move round-trip."""

import asyncio
import copy
import os
import sys
import unittest
import unittest.mock as mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "bot"))

import bot  # noqa: E402
from i18n import t  # noqa: E402

bot.get_guild_language = lambda *_a, **_k: "en"


def _m(uid, roles=None):
    d = {"user_id": uid, "name": uid.upper()}
    if roles:
        d["roles"] = roles
    return d


def _event():
    return {"mode": "player", "name": "Ev", "squads": {
        "Infantry 1": {"type": "infantry", "size": 2, "members": [_m("u1", ["Squad Leader"]), _m("u2")]},
        "Infantry 2": {"type": "infantry", "size": 2, "members": [_m("u3")]},
        "Vehicle 1": {"type": "vehicle", "size": 2, "members": [_m("v1")]},
    }}


def _ua(event):
    return {m["user_id"]: [n] for n, s in event["squads"].items() for m in s["members"]}


class _Store:
    """Fake persistence behind _get_event_by_dbid / save_event."""
    def __init__(self, event):
        self.event = event
        self.ua = _ua(event)

    def get(self, *_a):
        return copy.deepcopy(self.event), copy.deepcopy(self.ua), 1

    def save(self, _db_id, event, ua):
        self.event, self.ua = copy.deepcopy(event), copy.deepcopy(ua)


def _selects(view):
    return [c for c in view.children if hasattr(c, "options")]


def _button(view, key):
    return next(c for c in view.children if getattr(c, "label", None) == t(key, "en"))


class _Interaction:
    def __init__(self):
        self.message = None
        self.guild = None
        self.user = mock.Mock(name="user")
        self.user.name = "admin"
        self.response = mock.Mock()
        self.response.edit_message = mock.AsyncMock()


def _pick(sel, value):
    sel._values = [value]  # what discord.py fills from the interaction payload


class EditSquadsViewTest(unittest.TestCase):
    def setUp(self):
        self.store = _Store(_event())
        patches = [
            mock.patch.object(bot, "_get_event_by_dbid", side_effect=self.store.get),
            mock.patch.object(bot, "save_event", side_effect=self.store.save),
            mock.patch.object(bot, "send_to_log_channel", new=mock.AsyncMock()),
            mock.patch.object(bot, "update_event_displays", new=mock.AsyncMock()),
        ]
        for p in patches:
            p.start()
            self.addCleanup(p.stop)

    def _run(self, coro):
        return asyncio.run(coro)

    def test_admin_button_present_in_player_mode_only(self):
        for mode, present in (("player", True), ("rep", False)):
            with mock.patch.object(bot, "_get_event_by_dbid", return_value=({"mode": mode, "squads": {}}, {}, 1)):
                labels = [c.label for c in bot.AdminActionView(1, 2, 1).children if getattr(c, "label", None)]
            self.assertEqual(t("admin.edit_squads", "en") in labels, present)

    def test_page_one_lists_all_members_with_squad(self):
        view = bot._AdminEditSquadsView(1, 2, 1)
        (sel,) = _selects(view)
        self.assertEqual([o.value for o in sel.options], ["u1", "u2", "u3", "v1"])
        self.assertIn("Infantry 1", sel.options[0].label)
        self.assertIn("Infantry 1 (2/2)", view.content)

    def test_more_than_25_members_are_chained_not_dropped(self):
        self.store.event["squads"]["Infantry 1"]["members"] = [_m(f"p{i}") for i in range(30)]
        self.store.event["squads"]["Infantry 1"]["size"] = 30
        view = bot._AdminEditSquadsView(1, 2, 1)
        sels = _selects(view)
        self.assertEqual([len(s.options) for s in sels], [25, 7])  # 30 + u3 + v1

    def test_target_select_excludes_own_squad_and_other_types(self):
        view = bot._AdminEditSquadsView(1, 2, 1)
        _pick(_selects(view)[0], "u3")
        self._run(_selects(view)[0].callback(_Interaction()))
        (target,) = _selects(view)
        self.assertEqual([o.value for o in target.options], ["Infantry 1"])
        self.assertTrue(_button(view, "edit_squads.move_button").disabled)

    def test_no_other_squad_of_type(self):
        view = bot._AdminEditSquadsView(1, 2, 1)
        _pick(_selects(view)[0], "v1")
        self._run(_selects(view)[0].callback(_Interaction()))
        self.assertEqual(_selects(view), [])
        self.assertIn(t("edit_squads.no_other_squad", "en"), view._render())

    def test_full_target_needs_swap_partner(self):
        view = bot._AdminEditSquadsView(1, 2, 1)
        _pick(_selects(view)[0], "u3")
        self._run(_selects(view)[0].callback(_Interaction()))
        target = _selects(view)[0]
        _pick(target, "Infantry 1")
        self._run(target.callback(_Interaction()))
        target, swap = _selects(view)
        self.assertEqual([o.value for o in swap.options], ["u1", "u2"])
        self.assertTrue(_button(view, "edit_squads.move_button").disabled)
        _pick(swap, "u2")
        self._run(swap.callback(_Interaction()))
        self.assertFalse(_button(view, "edit_squads.move_button").disabled)

    def test_swap_round_trip_saves_and_returns_to_page_one(self):
        view = bot._AdminEditSquadsView(1, 2, 1)
        view.selected_uid, view.target, view.swap_uid = "u3", "Infantry 1", "u2"
        view._render()
        self._run(_button(view, "edit_squads.move_button").callback(_Interaction()))
        self.assertEqual(self.store.ua["u3"], ["Infantry 1"])
        self.assertEqual(self.store.ua["u2"], ["Infantry 2"])
        self.assertIsNone(view.selected_uid)
        self.assertIn("U3 ⇄ U2", view.last_result)
        bot.update_event_displays.assert_awaited_once()

    def test_move_twice_in_one_session(self):
        self.store.event["squads"]["Infantry 2"]["size"] = 3
        view = bot._AdminEditSquadsView(1, 2, 1)
        for uid in ("u1", "u2"):
            view.selected_uid, view.target = uid, "Infantry 2"
            view._render()
            self._run(_button(view, "edit_squads.move_button").callback(_Interaction()))
        self.assertEqual(self.store.event["squads"]["Infantry 1"]["members"], [])  # middle squad stays
        self.assertEqual(len(self.store.event["squads"]["Infantry 2"]["members"]), 3)

    def test_stale_move_reports_failure_without_saving(self):
        view = bot._AdminEditSquadsView(1, 2, 1)
        view.selected_uid, view.target = "u3", "Infantry 1"
        view._render()
        # Meanwhile someone else removed u3.
        self.store.event["squads"]["Infantry 2"]["members"] = []
        del self.store.ua["u3"]
        before = copy.deepcopy(self.store.event)
        self._run(_button(view, "edit_squads.move_button").callback(_Interaction()))
        self.assertEqual(view.last_result, t("edit_squads.failed", "en"))
        self.assertEqual(self.store.event, before)
        bot.update_event_displays.assert_not_awaited()


if __name__ == "__main__":
    unittest.main()
