#!/usr/bin/env python3
"""DM editor: confirm prompt + notifications for squad re-fits."""

import asyncio
import os
import sys
import tempfile
import unittest
from unittest.mock import AsyncMock, MagicMock, patch

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "bot"))

import database  # noqa: E402
import bot       # noqa: E402
import utils     # noqa: E402
from database import (DEFAULT_GUILD_SETTINGS, init_db, build_default_event, create_event,  # noqa: E402
                      save_event, get_event_by_id)
from i18n import t  # noqa: E402

GUILD, CH = 111111, 222222


def _run(coro):
    return asyncio.run(coro)


class TestPersistRefit(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
        self._tmp.close()
        self.addCleanup(setattr, database, "DB_FILE", database.DB_FILE)
        database.DB_FILE = self._tmp.name
        init_db()
        self.ev = build_default_event(dict(DEFAULT_GUILD_SETTINGS), "T", "31.12.2099", "20:00", mode="player",
                                      max_infantry_squads=4, max_vehicle_squads=0, max_heli_squads=0,
                                      max_caster_slots=0)
        self.ua = {}
        for i in range(20):
            utils._player_register(self.ev, self.ua, f"u{i}", f"P{i}", "infantry")
        self.db_id = create_event(GUILD, CH, self.ev)
        save_event(self.db_id, self.ev, self.ua)
        patches = [patch.object(bot, "update_event_displays", new=AsyncMock()),
                   patch.object(bot, "_notify_refit", new=AsyncMock()),
                   patch.object(bot.bot, "get_guild", return_value=None)]
        for p in patches:
            p.start()
            self.addCleanup(p.stop)

    def tearDown(self):
        for suffix in ("", "-wal", "-shm"):
            if os.path.exists(self._tmp.name + suffix):
                os.unlink(self._tmp.name + suffix)

    def _prop(self):
        return next(p for p in bot._EDIT_PROPERTIES if p[1] == "max_infantry_squads")

    def _reload(self):
        return get_event_by_id(GUILD, self.db_id)["event"]

    def test_shrink_asks_and_saves_nothing(self):
        status, text = _run(bot._persist_event_edit(GUILD, CH, self.db_id, self._prop(), 2, "en", "t"))
        self.assertEqual(status, "confirm")
        self.assertIn("Infantry 3", text)
        self.assertEqual(len(self._reload()["squads"]), 4)
        bot._notify_refit.assert_not_called()

    def test_confirmed_shrink_applies(self):
        status, _ = _run(bot._persist_event_edit(GUILD, CH, self.db_id, self._prop(), 2, "en", "t",
                                                 confirmed=True))
        self.assertEqual(status, "ok")
        ev = self._reload()
        self.assertEqual((len(ev["squads"]), len(ev["infantry_waitlist"])), (2, 8))
        bot._notify_refit.assert_called_once()

    def test_grow_saves_without_confirmation(self):
        status, _ = _run(bot._persist_event_edit(GUILD, CH, self.db_id, self._prop(), 6, "en", "t"))
        self.assertEqual(status, "ok")

    def test_confirm_reapplies_against_current_state(self):
        _run(bot._persist_event_edit(GUILD, CH, self.db_id, self._prop(), 2, "en", "t"))
        row = get_event_by_id(GUILD, self.db_id)
        utils._player_unregister(row["event"], row["user_assignments"], "u19")
        save_event(self.db_id, row["event"], row["user_assignments"])
        _run(bot._persist_event_edit(GUILD, CH, self.db_id, self._prop(), 2, "en", "t", confirmed=True))
        self.assertEqual(len(self._reload()["infantry_waitlist"]), 7)


class TestRefitTexts(unittest.TestCase):
    def test_summary_text(self):
        r = utils.RefitResult(removed_squads=["Infantry 3"], moved=[("u1", "Alice", "Infantry 1")],
                              waitlisted=[("u2", "Bob", "infantry")])
        text = bot._refit_summary_text(r, "en")
        self.assertIn("Infantry 3", text)
        self.assertIn("Bob", text)
        self.assertIn(t("edit.refit_moved", "en", count=1), text)

    def test_summary_text_localizes_and_caps_names(self):
        r = utils.RefitResult(removed_squads=["Infantry 3"],
                              waitlisted=[(f"u{i}", f"N{i}", "infantry") for i in range(12)])
        text = bot._refit_summary_text(r, "de")
        self.assertIn("Infanterie 3", text)
        self.assertIn("N9", text)
        self.assertNotIn("N10", text)
        self.assertIn("+2", text)

    def test_notify_refit_survives_dm_failure(self):
        ev = {"name": "T", "mode": "player", "event_message_id": None,
              "infantry_waitlist": [("Bob", "infantry", 1, "200", "Bob", [])]}
        r = utils.RefitResult(waitlisted=[("200", "Bob", "infantry")], moved=[("100", "Al", "Infantry 1")])
        fetch = AsyncMock(side_effect=Exception("dm closed"))
        with patch.object(bot.bot, "fetch_user", fetch):
            _run(bot._notify_refit(None, GUILD, CH, ev, {}, r, "en"))  # must not raise
        self.assertEqual(fetch.await_count, 2)

    def test_notify_refit_dms_position_and_squad(self):
        ev = {"name": "T", "mode": "player", "event_message_id": None,
              "infantry_waitlist": [("A", "infantry", 1, "100", "A", []), ("Bob", "infantry", 1, "200", "Bob", [])]}
        r = utils.RefitResult(waitlisted=[("200", "Bob", "infantry")], moved=[("300", "Cy", "Infantry 1")])
        user = MagicMock()
        user.send = AsyncMock()
        with patch.object(bot.bot, "fetch_user", AsyncMock(return_value=user)):
            _run(bot._notify_refit(None, GUILD, CH, ev, {}, r, "en"))
        sent = [c.args[0] for c in user.send.await_args_list]
        self.assertIn(t("refit.dm_waitlisted", "en", event="T", pos=2), sent)
        self.assertIn(t("refit.dm_moved", "en", event="T", squad="Infantry 1"), sent)

    def test_notify_refit_rep_dm_names_the_team(self):
        ev = {"name": "T", "mode": "rep", "event_message_id": None,
              "infantry_waitlist": [("Alpha", "infantry", 6, "a", "rep")]}
        r = utils.RefitResult(waitlisted=[("a", "Alpha", "infantry")])
        with patch.object(bot, "_send_squad_dm", new=AsyncMock()) as send:
            _run(bot._notify_refit(None, GUILD, CH, ev, {}, r, "en"))
        self.assertIn(t("refit.dm_waitlisted_team", "en", event="T", team="Alpha", pos=1), send.await_args.args[2])


class TestAdminEditSquadPromotes(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
        self._tmp.close()
        self.addCleanup(setattr, database, "DB_FILE", database.DB_FILE)
        database.DB_FILE = self._tmp.name
        init_db()
        self.addCleanup(lambda: [os.path.exists(self._tmp.name + s) and os.unlink(self._tmp.name + s)
                                 for s in ("", "-wal", "-shm")])
        ev = build_default_event(dict(DEFAULT_GUILD_SETTINGS), "T", "31.12.2099", "20:00", mode="rep",
                                 max_infantry_squads=2, max_vehicle_squads=0, max_heli_squads=0,
                                 max_caster_slots=0, large_infantry_squads={})
        ev["infantry_waitlist"] = [("Stuck", "infantry", 8, "s1", "rep")]  # size without a bucket
        self.db_id = create_event(GUILD, CH, ev)
        save_event(self.db_id, ev, {})
        for p in (patch.object(bot, "update_event_displays", new=AsyncMock()),
                  patch.object(bot, "send_feedback", new=AsyncMock()),
                  patch.object(bot, "send_to_log_channel", new=AsyncMock()),
                  patch.object(bot, "_notify_promoted_squads", new=AsyncMock()),
                  patch.object(bot, "check_organizer", new=AsyncMock(return_value=True))):
            p.start()
            self.addCleanup(p.stop)

    def test_correcting_a_waitlist_entry_promotes_it(self):
        inter = MagicMock()
        inter.guild.id, inter.channel_id = GUILD, CH
        _run(bot.admin_edit_squad_cmd.callback(inter, "Stuck", 6))
        ev = get_event_by_id(GUILD, self.db_id)["event"]
        self.assertEqual(ev["infantry_waitlist"], [])
        self.assertEqual(ev["squads"]["s1"]["size"], 6)

    def test_player_mode_event_is_refused(self):
        row = get_event_by_id(GUILD, self.db_id)
        row["event"]["mode"] = "player"
        save_event(self.db_id, row["event"], row["user_assignments"])
        inter = MagicMock()
        inter.guild.id, inter.channel_id = GUILD, CH
        _run(bot.admin_edit_squad_cmd.callback(inter, "Stuck", 6))
        ev = get_event_by_id(GUILD, self.db_id)["event"]
        self.assertEqual([tuple(e) for e in ev["infantry_waitlist"]], [("Stuck", "infantry", 8, "s1", "rep")])
        self.assertNotIn("s1", ev["squads"])
        bot.send_feedback.assert_awaited_once_with(inter, t("admin.edit_squad_rep_only", bot._lang(inter)), ephemeral=True)


if __name__ == "__main__":
    unittest.main()
