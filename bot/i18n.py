#!/usr/bin/env python3
"""
Internationalization module for the Event Registration Bot.
Supports German (de) and English (en). Default language: German.
"""

from typing import Optional

SUPPORTED_LANGUAGES = {"de", "en"}
DEFAULT_LANGUAGE = "de"

# ---------------------------------------------------------------------------
# Translation strings keyed by dotted path
# ---------------------------------------------------------------------------
_STRINGS: dict[str, dict[str, str]] = {
    # ── General ───────────────────────────────────────────────────────────
    "general.no_active_event": {
        "de": "Es gibt derzeit kein aktives Event in diesem Kanal.",
        "en": "There is no active event in this channel.",
    },
    "general.event_no_longer_exists": {
        "de": "Dieses Event existiert nicht mehr. Bitte aktualisiere den Kanal.",
        "en": "This event no longer exists. Please refresh the channel.",
    },
    "picker.choose_event": {
        "de": "In diesem Kanal gibt es mehrere Events – bitte wähle eines aus:",
        "en": "This channel has multiple events — please pick one:",
    },
    "general.no_permission": {
        "de": "Du hast keine Berechtigung für diese Aktion.",
        "en": "You do not have permission for this action.",
    },
    "general.requires_organizer": {
        "de": "Nur Mitglieder mit der Organisator-Rolle können diese Aktion ausführen.",
        "en": "Only members with the organizer role can perform this action.",
    },
    "general.requires_admin": {
        "de": "Nur Server-Administratoren können diese Aktion ausführen.",
        "en": "Only server administrators can perform this action.",
    },
    "general.cancelled": {
        "de": "Abgebrochen.",
        "en": "Cancelled.",
    },
    "general.timeout": {
        "de": "Zeitüberschreitung. Bitte starte den Vorgang neu.",
        "en": "Timeout. Please start the process again.",
    },
    "general.error": {
        "de": "Ein Fehler ist aufgetreten: {error}",
        "en": "An error occurred: {error}",
    },
    "general.success": {
        "de": "Erfolgreich!",
        "en": "Success!",
    },
    "general.confirm": {
        "de": "Bestätigen",
        "en": "Confirm",
    },
    "general.cancel": {
        "de": "Abbrechen",
        "en": "Cancel",
    },
    "general.yes": {
        "de": "Ja",
        "en": "Yes",
    },
    "general.no": {
        "de": "Nein",
        "en": "No",
    },
    "general.back": {
        "de": "Zurück",
        "en": "Back",
    },
    "general.skip": {
        "de": "Überspringen",
        "en": "Skip",
    },
    "general.done": {
        "de": "Fertig",
        "en": "Done",
    },
    "time.seconds": {
        "de": "{n} Sekunden",
        "en": "{n} seconds",
    },
    "time.minute": {
        "de": "1 Minute",
        "en": "1 minute",
    },
    "time.minutes": {
        "de": "{n} Minuten",
        "en": "{n} minutes",
    },
    "time.hour": {
        "de": "1 Stunde",
        "en": "1 hour",
    },
    "time.hours": {
        "de": "{n} Stunden",
        "en": "{n} hours",
    },

    # ── Setup ─────────────────────────────────────────────────────────────
    "setup.welcome": {
        "de": "**Server-Setup für den Event-Bot**\nBitte wähle die Organisator-Rolle, die Events verwalten darf.",
        "en": "**Server setup for the Event Bot**\nPlease select the organizer role that may manage events.",
    },
    "setup.role_set": {
        "de": "Organisator-Rolle wurde auf **{role}** gesetzt.",
        "en": "Organizer role set to **{role}**.",
    },
    "setup.language_set": {
        "de": "Sprache wurde auf **{language}** gesetzt.",
        "en": "Language set to **{language}**.",
    },
    "setup.log_channel_set": {
        "de": "Log-Kanal wurde auf **#{channel}** gesetzt.",
        "en": "Log channel set to **#{channel}**.",
    },
    "setup.complete": {
        "de": "Setup abgeschlossen! Du kannst die Einstellungen jederzeit mit `/set_*` ändern.",
        "en": "Setup complete! You can change settings anytime with `/set_*`.",
    },
    "setup.already_configured": {
        "de": "Dieser Server ist bereits konfiguriert. Nutze `/set_*` um Einstellungen zu ändern.",
        "en": "This server is already configured. Use `/set_*` to change settings.",
    },
    "setup.not_configured": {
        "de": "Dieser Server ist noch nicht konfiguriert. Ein Administrator muss zuerst `/setup` ausführen.",
        "en": "This server is not configured yet. An administrator must run `/setup` first.",
    },

    # ── Set commands ──────────────────────────────────────────────────────
    "set.organizer_role": {
        "de": "Organisator-Rolle wurde auf **{role}** geändert.",
        "en": "Organizer role changed to **{role}**.",
    },
    "set.language": {
        "de": "Sprache wurde auf **{language_name}** geändert.",
        "en": "Language changed to **{language_name}**.",
    },
    "set.log_channel": {
        "de": "Log-Kanal wurde auf **#{channel}** geändert.",
        "en": "Log channel changed to **#{channel}**.",
    },
    "set.value_too_low": {
        "de": "Der Wert muss mindestens {min} sein.",
        "en": "The value must be at least {min}.",
    },

    # ── Event channel ─────────────────────────────────────────────────────
    "channel.set": {
        "de": "Dieser Kanal wurde als Event-Kanal festgelegt.",
        "en": "This channel has been set as the event channel.",
    },
    "channel.already_has_event": {
        "de": "In diesem Kanal gibt es bereits ein aktives Event.",
        "en": "There is already an active event in this channel.",
    },
    "channel.not_set": {
        "de": "Es wurde noch kein Event-Kanal gesetzt. Verwende `/set_channel`.",
        "en": "No event channel has been set yet. Use `/set_channel`.",
    },

    # ── Event creation ────────────────────────────────────────────────────
    "event.create_title": {
        "de": "Neues Event erstellen",
        "en": "Create new event",
    },
    "event.mode_select_title": {
        "de": "Event erstellen – Anmelde-Modus wählen",
        "en": "Create event – choose a registration mode",
    },
    "event.mode_select_desc": {
        "de": "Wähle, wie sich Teilnehmer für dieses Event anmelden:",
        "en": "Choose how participants register for this event:",
    },
    "event.mode_rep_name": {
        "de": "🪖 Vertreter-Modus",
        "en": "🪖 Representative mode",
    },
    "event.mode_rep_desc": {
        "de": "Ein Vertreter meldet komplette Squads an – mit Squad-Name und Typ (Infanterie/Fahrzeug/Heli). Mehrere Squads pro Vertreter möglich, Caster können sich anmelden.",
        "en": "A representative registers complete squads – with squad name and type (Infantry/Vehicle/Heli). Multiple squads per representative are possible, casters can register.",
    },
    "event.mode_player_name": {
        "de": "🎮 Spieler-Modus",
        "en": "🎮 Player mode",
    },
    "event.mode_player_desc": {
        "de": "Spieler melden sich einzeln an und wählen nur ihren Squad-Typ (optional eine Rolle wie Squad-Leiter, Medic oder Pilot). Der Bot füllt die Squads automatisch in Anmelde-Reihenfolge (Infanterie 1, Infanterie 2 …) und legt beim Event-Start teilweise gefüllte Squads zusammen (auch manuell durch die Orga möglich). 1 Squad pro Person, keine Caster.",
        "en": "Players sign up individually and only pick their squad type (optionally a role like Squad Leader, Medic or Pilot). The bot auto-fills squads in sign-up order (Infantry 1, Infantry 2 …) and merges partially-filled squads when the event starts (organizers can also trigger this manually). 1 squad per person, no casters.",
    },
    "event.mode_rep_button": {
        "de": "Vertreter-Modus",
        "en": "Representative mode",
    },
    "event.mode_player_button": {
        "de": "Spieler-Modus",
        "en": "Player mode",
    },
    "event.config_title": {
        "de": "Server-Konfiguration",
        "en": "Server Configuration",
    },
    "event.server_max_label": {
        "de": "Server Max Spieler",
        "en": "Server Max Players",
    },
    "event.seats_label": {
        "de": "Plätze gesamt",
        "en": "Total seats",
    },
    "event.max_casters_label": {
        "de": "Max Caster (0 = deaktiviert)",
        "en": "Max Casters (0 = disabled)",
    },
    "event.squad_sizes_label": {
        "de": "Squad-Größen (Inf / Fahr / Heli)",
        "en": "Squad Sizes (Inf / Veh / Heli)",
    },
    "event.max_vehicles_label": {
        "de": "Max Fahrzeug-Squads (0 = deaktiviert)",
        "en": "Max Vehicle Squads (0 = disabled)",
    },
    "event.max_helis_label": {
        "de": "Max Heli-Squads (0 = deaktiviert)",
        "en": "Max Heli Squads (0 = disabled)",
    },
    "event.config_prompt": {
        "de": "Passe die Server-Konfiguration an:",
        "en": "Customize server configuration:",
    },
    "event.config_continue": {
        "de": "Weiter",
        "en": "Continue",
    },
    "event.invalid_squad_sizes": {
        "de": "Ungültiges Format. Verwende: Zahl / Zahl / Zahl (z.B. 6 / 2 / 1), jeweils 1–9 — Squads können maximal 9 Spieler beherbergen.",
        "en": "Invalid format. Use: Number / Number / Number (e.g. 6 / 2 / 1), each 1–9 — squads can hold at most 9 players.",
    },
    "event.name_label": {
        "de": "Event-Name",
        "en": "Event name",
    },
    "event.date_label": {
        "de": "Datum (TT.MM.JJJJ)",
        "en": "Date (DD.MM.YYYY)",
    },
    "event.time_label": {
        "de": "Uhrzeit (HH:MM)",
        "en": "Time (HH:MM)",
    },
    "event.description_label": {
        "de": "Beschreibung (optional)",
        "en": "Description (optional)",
    },
    "event.created": {
        "de": "Event **{name}** wurde erfolgreich erstellt! {reg_info}",
        "en": "Event **{name}** created successfully! {reg_info}",
    },
    "event.already_exists_in_channel": {
        "de": "In diesem Kanal existiert bereits ein aktives Event. Bitte lösche es zuerst.",
        "en": "An active event already exists in this channel. Please delete it first.",
    },
    "event.invalid_date": {
        "de": "Ungültiges Datumsformat. Bitte verwende TT.MM.JJJJ.",
        "en": "Invalid date format. Please use DD.MM.YYYY.",
    },
    "event.reg_after_event": {
        "de": "Der Anmeldebeginn muss vor dem Eventstart liegen.",
        "en": "Registration start must be before the event start.",
    },
    "event.invalid_time": {
        "de": "Ungültige Uhrzeit. Format: HH:MM (z.B. 20:00)",
        "en": "Invalid time. Format: HH:MM (e.g. 20:00)",
    },

    # ── Event deletion ────────────────────────────────────────────────────
    "event.delete_confirm": {
        "de": "Bist du sicher, dass du das Event **{name}** löschen möchtest?\nAlle Anmeldungen werden gelöscht.",
        "en": "Are you sure you want to delete the event **{name}**?\nAll registrations will be deleted.",
    },
    "event.delete_confirm_title": {
        "de": "Event wirklich löschen?",
        "en": "Really delete event?",
    },
    "event.delete_button": {
        "de": "Ja, Event löschen",
        "en": "Yes, delete event",
    },
    "event.deleted": {
        "de": "Das Event **{name}** wurde gelöscht.",
        "en": "The event **{name}** has been deleted.",
    },
    "event.deleted_title": {
        "de": "(Gelöscht)",
        "en": "(Deleted)",
    },
    "event.nothing_to_delete": {
        "de": "Es gibt kein aktives Event zum Löschen in diesem Kanal.",
        "en": "There is no active event to delete in this channel.",
    },

    # ── Event expiry ──────────────────────────────────────────────────────
    "event.expired_log": {
        "de": "Event '{name}' ist abgelaufen und wurde automatisch entfernt.",
        "en": "Event '{name}' has expired and was automatically removed.",
    },
    "event.summary_title": {
        "de": "Zusammenfassung: {name}",
        "en": "Summary: {name}",
    },
    "event.summary_date": {
        "de": "Datum",
        "en": "Date",
    },
    "event.summary_squads": {
        "de": "Squads",
        "en": "Squads",
    },
    "event.summary_casters": {
        "de": "Caster",
        "en": "Casters",
    },
    "event.summary_waitlist": {
        "de": "Warteliste",
        "en": "Waitlist",
    },
    "event.summary_players": {
        "de": "Spieler",
        "en": "Players",
    },
    "event.summary_slots_used": {
        "de": "{used}/{max} Spielerplätze belegt",
        "en": "{used}/{max} player slots used",
    },

    # ── Registration ──────────────────────────────────────────────────────
    "reg.open": {
        "de": "Offen",
        "en": "Open",
    },
    "reg.closed": {
        "de": "Geschlossen",
        "en": "Closed",
    },
    "reg.not_open_yet": {
        "de": "Noch nicht geöffnet",
        "en": "Not open yet",
    },
    "reg.opens_at": {
        "de": "Öffnet <t:{ts}:f>",
        "en": "Opens <t:{ts}:f>",
    },
    "reg.closed_message": {
        "de": "Die Anmeldungen für dieses Event sind geschlossen.",
        "en": "Registration for this event is closed.",
    },
    "reg.not_open_message": {
        "de": "Die Registrierung ist noch nicht geöffnet.",
        "en": "Registration is not open yet.",
    },
    "reg.event_started": {
        "de": "Das Event hat bereits begonnen. Eine Anmeldung ist nicht mehr möglich.",
        "en": "The event has already started. Registration is no longer possible.",
    },
    "reg.opened_announcement": {
        "de": "**Die Registrierung für {name} ist jetzt geöffnet!**\nRegistriert euch jetzt!",
        "en": "**Registration for {name} is now open!**\nRegister now!",
    },
    "reg.early_access_announcement": {
        "de": "**Ihr habt Early Access zur Anmeldung für {name}!**\nIhr könnt eure Squads bereits jetzt anmelden.",
        "en": "**You have early access to register for {name}!**\nYou can register your squads now.",
    },
    "reg.opens_soon": {
        "de": "**Die Anmeldung für {name} öffnet um <t:{ts}:f> in {remaining}!**\n\n**Es wird eine Nachricht gesendet, sobald die Anmeldung geöffnet ist!**\n_Die Eröffnung kann sich aufgrund von Netzwerkverzögerung um einige Sekunden verzögern._",
        "en": "**Registration for {name} opens at <t:{ts}:f> in {remaining}!**\n\n**A message will be sent when registration opens!**\n_The opening may be delayed by a few seconds due to network latency._",
    },
    "reg.opened_now": {
        "de": "Registrierung ist sofort geöffnet.",
        "en": "Registration is open immediately.",
    },
    "reg.opens_at_info": {
        "de": "Registrierung öffnet <t:{ts}:f>.",
        "en": "Registration opens <t:{ts}:f>.",
    },
    "reg.manually_opened": {
        "de": "Die Registrierung für '{name}' wurde geöffnet!",
        "en": "Registration for '{name}' has been opened!",
    },
    "reg.already_open": {
        "de": "Die Registrierung ist bereits geöffnet.",
        "en": "Registration is already open.",
    },
    "reg.manually_closed": {
        "de": "Die Anmeldungen für '{name}' wurden geschlossen.",
        "en": "Registration for '{name}' has been closed.",
    },
    "reg.open_confirm_title": {
        "de": "Anmeldung öffnen?",
        "en": "Open registration?",
    },
    "reg.open_confirm": {
        "de": "Möchtest du die Anmeldung für **{name}** öffnen?",
        "en": "Open registration for **{name}**?",
    },
    "reg.open_confirm_ping": {
        "de": "⚠️ Beim Öffnen wird eine Benachrichtigung gesendet an: {targets}",
        "en": "⚠️ Opening will send a notification to: {targets}",
    },
    "reg.open_button": {
        "de": "Öffnen",
        "en": "Open",
    },
    "reg.close_confirm_title": {
        "de": "Anmeldung schließen?",
        "en": "Close registration?",
    },
    "reg.close_confirm": {
        "de": "Möchtest du die Anmeldung für **{name}** schließen?",
        "en": "Close registration for **{name}**?",
    },
    "reg.close_button": {
        "de": "Schließen",
        "en": "Close",
    },

    # ── Squad consolidation (player mode) ─────────────────────────────────
    "consolidate.confirm_title": {
        "de": "Squads zusammenlegen?",
        "en": "Consolidate squads?",
    },
    "consolidate.confirm": {
        "de": "Teilweise gefüllte Squads von **{name}** werden zusammengelegt und leere Squads entfernt. Fortfahren?",
        "en": "Partially-filled squads of **{name}** will be merged and emptied squads removed. Continue?",
    },
    "consolidate.confirm_button": {
        "de": "Zusammenlegen",
        "en": "Consolidate",
    },
    "consolidate.done": {
        "de": "Squads zusammengelegt — {count} Squad(s) entfernt.",
        "en": "Squads consolidated — {count} squad(s) removed.",
    },
    "consolidate.none": {
        "de": "Es gibt nichts zusammenzulegen — alle Squads sind bereits kompakt.",
        "en": "Nothing to consolidate — all squads are already compact.",
    },
    "consolidate.player_mode_only": {
        "de": "Zusammenlegen ist nur im Spieler-Modus möglich.",
        "en": "Consolidation is only available in player mode.",
    },

    # ── Edit squads (player mode) ─────────────────────────────────────────
    "edit_squads.pick_player": {
        "de": "Spieler wählen ({a}–{b})",
        "en": "Pick player ({a}–{b})",
    },
    "edit_squads.pick_target": {
        "de": "Ziel-Squad wählen",
        "en": "Pick target squad",
    },
    "edit_squads.pick_swap": {
        "de": "Ziel ist voll — tauschen mit …",
        "en": "Target is full — swap with …",
    },
    "edit_squads.move_button": {
        "de": "Verschieben",
        "en": "Move",
    },
    "edit_squads.back_button": {
        "de": "Zurück",
        "en": "Back",
    },
    "edit_squads.done_button": {
        "de": "Fertig",
        "en": "Done",
    },
    "edit_squads.selected": {
        "de": "Ausgewählt: **{name}** ({squad})",
        "en": "Selected: **{name}** ({squad})",
    },
    "edit_squads.no_other_squad": {
        "de": "Es gibt keinen anderen Squad dieses Typs.",
        "en": "There is no other squad of this type.",
    },
    "edit_squads.moved": {
        "de": "✅ {name} → {squad}",
        "en": "✅ {name} → {squad}",
    },
    "edit_squads.swapped": {
        "de": "✅ {name} ⇄ {other}",
        "en": "✅ {name} ⇄ {other}",
    },
    "edit_squads.failed": {
        "de": "⚠️ Verschieben nicht möglich — die Squads haben sich inzwischen geändert.",
        "en": "⚠️ Move not possible — the squads changed in the meantime.",
    },

    # ── Squad registration ────────────────────────────────────────────────
    "squad.register_title": {
        "de": "Squad anmelden",
        "en": "Register squad",
    },
    "squad.step_1_title": {
        "de": "Squad anmelden",
        "en": "Register squad",
    },
    "squad.step_1_desc": {
        "de": "Wähle den Squad-Typ:",
        "en": "Choose squad type:",
    },
    "squad.type_select": {
        "de": "Squad-Typ wählen...",
        "en": "Choose squad type...",
    },
    "squad.type_infantry": {
        "de": "⚔️ Infanterie ({size} Spieler)",
        "en": "⚔️ Infantry ({size} players)",
    },
    "squad.type_infantry_sized": {
        "de": "⚔️ Infanterie ({size} Spieler) · {count}x",
        "en": "⚔️ Infantry ({size} players) · {count}x",
    },
    "squad.waitlisted_mirror": {
        "de": "Der letzte Squad-Slot ist für das Gegenstück eines übergroßen Squads reserviert. Squad **{name}** ({type}, {size} Spieler) wurde auf die Warteliste gesetzt (Position {pos}). {info}",
        "en": "The last squad slot is reserved for an oversized squad's mirror. Squad **{name}** ({type}, {size} players) has been waitlisted (position {pos}). {info}",
    },
    "squad.size_unavailable": {
        "de": "Diese Squad-Größe ist nicht mehr verfügbar. Bitte öffne die Anmeldung erneut und wähle eine aktuelle Option.",
        "en": "This squad size is no longer available. Please reopen the registration dialog and pick a current option.",
    },
    "squad.type_vehicle": {
        "de": "🛺 Fahrzeug ({size} Spieler)",
        "en": "🛺 Vehicle ({size} players)",
    },
    "squad.type_heli": {
        "de": "🚁 Heli ({size} Spieler)",
        "en": "🚁 Heli ({size} players)",
    },
    "squad.name_label": {
        "de": "Squad-Name",
        "en": "Squad name",
    },
    "squad.name_placeholder": {
        "de": "Gib den Namen deines Squads ein",
        "en": "Enter your squad name",
    },
    "squad.selected_type": {
        "de": "**Typ:** {label}",
        "en": "**Type:** {label}",
    },
    "squad.continue": {
        "de": "Weiter",
        "en": "Continue",
    },
    "squad.registered": {
        "de": "Squad **{name}** ({type}, {size} Spieler) wurde erfolgreich angemeldet! {info}",
        "en": "Squad **{name}** ({type}, {size} players) registered successfully! {info}",
    },
    "squad.waitlisted": {
        "de": "Nicht genügend Plätze! Squad **{name}** ({type}, {size} Spieler) wurde auf die Warteliste gesetzt (Position {pos}). {info}",
        "en": "Not enough slots! Squad **{name}** ({type}, {size} players) has been waitlisted (position {pos}). {info}",
    },
    "squad.type_full": {
        "de": "Alle {type}-Plätze sind belegt! Squad **{name}** ({type}, {size} Spieler) wurde auf die Warteliste gesetzt (Position {pos}). {info}",
        "en": "All {type} slots are taken! Squad **{name}** ({type}, {size} players) has been waitlisted (position {pos}). {info}",
    },
    "squad.max_reached": {
        "de": "Du hast bereits {current}/{max} Squads angemeldet.",
        "en": "You already have {current}/{max} squads registered.",
    },
    "squad.already_assigned": {
        "de": "Du bist bereits dem Squad '{name}' zugewiesen.",
        "en": "You are already assigned to squad '{name}'.",
    },
    "squad.your_squads_info": {
        "de": "(Deine Squads: {current}/{max})",
        "en": "(Your squads: {current}/{max})",
    },
    "squad.cap_info_seat": {
        "de": "Vorab-Zugang-Slots: {usage}",
        "en": "Early-access slots: {usage}",
    },
    "squad.cap_info_squads": {
        "de": "Vorab-Zugang-Squads: {usage}",
        "en": "Early-access squads: {usage}",
    },
    "squad.unregistered": {
        "de": "Squad **{name}** wurde abgemeldet.",
        "en": "Squad **{name}** has been unregistered.",
    },
    "squad.not_found": {
        "de": "Squad '{name}' ist weder angemeldet noch auf der Warteliste.",
        "en": "Squad '{name}' is neither registered nor on the waitlist.",
    },
    "squad.moved_from_waitlist": {
        "de": "Dein Squad **{name}** ist von der Warteliste ins Event nachgerückt!",
        "en": "Your squad **{name}** has moved from the waitlist into the event!",
    },
    "squad.unregister_confirm": {
        "de": "Bist du sicher, dass du dein Squad **{name}** abmelden möchtest?\n\nDiese Aktion kann nicht rückgängig gemacht werden!",
        "en": "Are you sure you want to unregister your squad **{name}**?\n\nThis action cannot be undone!",
    },
    "squad.unregister_title": {
        "de": "Squad wirklich abmelden?",
        "en": "Really unregister squad?",
    },
    "squad.unregister_button": {
        "de": "Ja, abmelden",
        "en": "Yes, unregister",
    },
    "squad.pick_to_unregister": {
        "de": "Wähle das Squad, das du abmelden möchtest:",
        "en": "Choose the squad you want to unregister:",
    },
    "squad.no_role": {
        "de": "Du hast nicht die erforderliche Rolle, um Squads anzumelden.",
        "en": "You don't have the required role to register squads.",
    },

    # ── Caster registration ───────────────────────────────────────────────
    "caster.register": {
        "de": "Als Caster anmelden",
        "en": "Register as caster",
    },
    "caster.registered": {
        "de": "Du wurdest erfolgreich als Caster angemeldet!",
        "en": "You have been registered as a caster!",
    },
    "caster.waitlisted": {
        "de": "Beide Caster-Plätze sind belegt. Du wurdest auf die Caster-Warteliste gesetzt (Position {pos}).",
        "en": "All caster slots are full. You have been waitlisted (position {pos}).",
    },
    "caster.already_registered": {
        "de": "Du bist bereits als Caster angemeldet.",
        "en": "You are already registered as a caster.",
    },
    "caster.unregistered": {
        "de": "Du wurdest als Caster abgemeldet.",
        "en": "You have been unregistered as a caster.",
    },
    "caster.not_registered": {
        "de": "Du bist nicht als Caster angemeldet.",
        "en": "You are not registered as a caster.",
    },
    "caster.disabled": {
        "de": "Caster-Anmeldung ist deaktiviert.",
        "en": "Caster registration is disabled.",
    },
    "caster.moved_from_waitlist": {
        "de": "Du bist von der Caster-Warteliste nachgerückt und jetzt als Caster angemeldet!",
        "en": "You've moved up from the caster waitlist and are now registered as a caster!",
    },
    "caster.unregister_confirm": {
        "de": "Bist du sicher, dass du dich als Caster abmelden möchtest?",
        "en": "Are you sure you want to unregister as a caster?",
    },
    "caster.unregister_title": {
        "de": "Caster wirklich abmelden?",
        "en": "Really unregister as caster?",
    },
    "caster.no_role": {
        "de": "Du hast nicht die erforderliche Rolle, um dich als Caster anzumelden.",
        "en": "You don't have the required role to register as a caster.",
    },

    # ── Caster stream links ───────────────────────────────────────────────
    "caster.stream_modal_title": {
        "de": "Als Caster anmelden",
        "en": "Register as caster",
    },
    "caster.stream_modal_title_edit": {
        "de": "Stream-Link bearbeiten",
        "en": "Edit stream link",
    },
    "caster.stream_link_label": {
        "de": "Stream-Link (optional)",
        "en": "Stream link (optional)",
    },
    "caster.stream_link_placeholder": {
        "de": "https://twitch.tv/deinkanal — leer lassen für keinen Link",
        "en": "https://twitch.tv/yourchannel — leave empty for no link",
    },
    "caster.stream_link_invalid": {
        "de": "Ungültiger Stream-Link. Er muss mit http:// oder https:// beginnen und darf keine Leerzeichen oder Klammern enthalten.",
        "en": "Invalid stream link. It must start with http:// or https:// and must not contain spaces or brackets.",
    },
    "caster.stream_link_updated": {
        "de": "Dein Stream-Link wurde gespeichert.",
        "en": "Your stream link has been saved.",
    },
    "caster.stream_link_removed": {
        "de": "Dein Stream-Link wurde entfernt.",
        "en": "Your stream link has been removed.",
    },
    "caster.stream_links_disabled": {
        "de": "Stream-Links sind für dieses Event deaktiviert.",
        "en": "Stream links are disabled for this event.",
    },

    # ── Event embed / display ─────────────────────────────────────────────
    "embed.stream_link": {
        "de": "🔴 Stream",
        "en": "🔴 Stream",
    },
    "embed.title": {
        "de": "Event: {name}",
        "en": "Event: {name}",
    },
    "embed.deleted_title": {
        "de": "Event: {name} (Gelöscht)",
        "en": "Event: {name} (Deleted)",
    },
    "embed.no_description": {
        "de": "Keine Beschreibung verfügbar",
        "en": "No description available",
    },
    "embed.event_start": {
        "de": "📅 Event-Start",
        "en": "📅 Event start",
    },
    "embed.registration": {
        "de": "📋 Registrierung",
        "en": "📋 Registration",
    },
    "embed.reminder": {
        "de": "🔔 Erinnerung",
        "en": "🔔 Reminder",
    },
    "embed.reminder_value": {
        "de": "{minutes} Min. vor Start",
        "en": "{minutes} min before start",
    },
    "embed.no_squad_leader": {
        "de": "kein Squad Leader",
        "en": "no Squad Leader",
    },
    "embed.reminder_sent": {
        "de": "{minutes} Min. vorher (gesendet)",
        "en": "{minutes} min before (sent)",
    },
    "embed.server_overview": {
        "de": "🖥️ Server",
        "en": "🖥️ Server",
    },
    "embed.seats_overview": {
        "de": "📋 Plätze",
        "en": "📋 Seats",
    },
    "embed.server_overview_value": {
        "de": "{cap} Plätze ({free} frei)\nUngenutzt: {unused}",
        "en": "{cap} slots ({free} free)\nUnused: {unused}",
    },
    "embed.server_overview_value_no_unused": {
        "de": "{cap} Plätze ({free} frei)",
        "en": "{cap} slots ({free} free)",
    },
    "embed.max_per_user_label": {
        "de": "👤 Squads pro Spieler: {count}",
        "en": "👤 Squads per user: {count}",
    },
    "embed.no_entries": {
        "de": "-",
        "en": "-",
    },
    "embed.caster_overview_compact": {
        "de": "🎙️ Caster ({count}/{max})",
        "en": "🎙️ Casters ({count}/{max})",
    },
    "embed.type_infantry": {
        "de": "⚔️ Infanterie",
        "en": "⚔️ Infantry",
    },
    "embed.type_vehicle": {
        "de": "🛺 Fahrzeug",
        "en": "🛺 Vehicle",
    },
    "embed.type_heli": {
        "de": "🚁 Heli",
        "en": "🚁 Heli",
    },
    # Plain (no emoji) labels for localizing auto-generated player-mode squad
    # names, e.g. the stored "Infantry 1" renders as "Infanterie 1" in German.
    "squad.label_infantry": {
        "de": "Infanterie",
        "en": "Infantry",
    },
    "squad.label_vehicle": {
        "de": "Fahrzeug",
        "en": "Vehicle",
    },
    "squad.label_heli": {
        "de": "Heli",
        "en": "Heli",
    },
    "embed.squads_label": {
        "de": "Squads",
        "en": "Squads",
    },
    "embed.waitlist_label": {
        "de": "⏳ Warteliste ({count})",
        "en": "⏳ Waitlist ({count})",
    },
    "embed.type_waitlist_label": {
        "de": "⏳ {type}-Warteliste ({count})",
        "en": "⏳ {type} Waitlist ({count})",
    },
    "embed.caster_waitlist_label": {
        "de": "⏳ Caster-Warteliste ({count})",
        "en": "⏳ Caster waitlist ({count})",
    },
    "embed.footer": {
        "de": "Nutze die Buttons unten, um dich anzumelden.",
        "en": "Use the buttons below to register.",
    },

    # ── Buttons ───────────────────────────────────────────────────────────
    "button.register_squad": {
        "de": "Squad anmelden",
        "en": "Register squad",
    },
    "button.join": {
        "de": "Anmelden",
        "en": "Register",
    },
    "button.register_caster": {
        "de": "Als Caster anmelden",
        "en": "Register as caster",
    },
    "player.pick_type_title": {
        "de": "Wähle deinen Squad-Typ",
        "en": "Pick your squad type",
    },
    "player.pick_type_desc": {
        "de": "Wähle deinen Squad-Typ und – optional – deine Rolle. Du wirst automatisch einem passenden Squad zugewiesen.",
        "en": "Pick your squad type and – optionally – your role. You will be auto-assigned to a fitting squad.",
    },
    "player.role_select_placeholder": {
        "de": "Rolle(n) wählen (optional)…",
        "en": "Choose role(s) (optional)…",
    },
    "player.role_dont_care": {
        "de": "Egal",
        "en": "I don't care",
    },
    "player.registered": {
        "de": "✅ Du bist registriert in **{squad}** ({type}{role_suffix}).",
        "en": "✅ You are registered in **{squad}** ({type}{role_suffix}).",
    },
    "player.waitlisted": {
        "de": "⏳ Alle {type}-Plätze sind belegt. Du stehst auf der Warteliste.",
        "en": "⏳ All {type} slots are full. You are on the waitlist.",
    },
    "player.already_registered": {
        "de": "Du bist bereits registriert. Ein Spieler, eine Registrierung.",
        "en": "You are already registered. One user, one registration.",
    },
    "player.invalid_type": {
        "de": "Ungültiger Squad-Typ.",
        "en": "Invalid squad type.",
    },
    "player.not_registered": {
        "de": "Du bist nicht registriert.",
        "en": "You are not registered.",
    },
    "player.unregistered": {
        "de": "✅ Du wurdest aus **{squad}** abgemeldet.",
        "en": "✅ You have been unregistered from **{squad}**.",
    },
    "player.moved_from_waitlist": {
        "de": "🎉 Du bist von der Warteliste in **{squad}** nachgerückt!",
        "en": "🎉 You have been moved from the waitlist into **{squad}**!",
    },
    "player.unregister_confirm_title": {
        "de": "Abmeldung bestätigen",
        "en": "Confirm unregister",
    },
    "player.unregister_confirm": {
        "de": "Möchtest du dich wirklich aus **{squad}** abmelden? Du verlierst deinen Platz.",
        "en": "Do you really want to unregister from **{squad}**? You will lose your spot.",
    },
    "player.unregister_waitlist_confirm": {
        "de": "Möchtest du dich wirklich von der **{type}**-Warteliste abmelden? Du verlierst deinen Wartelistenplatz.",
        "en": "Do you really want to remove yourself from the **{type}** waitlist? You will lose your waitlist spot.",
    },
    "player.waitlist_unregistered": {
        "de": "✅ Du wurdest von der **{type}**-Warteliste entfernt.",
        "en": "✅ You have been removed from the **{type}** waitlist.",
    },
    "player.not_player_mode": {
        "de": "Dieses Event ist nicht im Player-Modus.",
        "en": "This event is not in player mode.",
    },
    "log.player_registered": {
        "de": "Spieler registriert: {user} → {squad} ({type}{role_suffix})",
        "en": "Player registered: {user} → {squad} ({type}{role_suffix})",
    },
    "log.player_waitlisted": {
        "de": "Spieler auf Warteliste: {user} ({type})",
        "en": "Player waitlisted: {user} ({type})",
    },
    "log.player_unregistered": {
        "de": "Spieler abgemeldet: {user} ← {squad}",
        "en": "Player unregistered: {user} ← {squad}",
    },
    "log.player_moved": {
        "de": "Spieler nachgerückt: {name} → {squad}",
        "en": "Player promoted from waitlist: {name} → {squad}",
    },
    "log.player_waitlist_removed": {
        "de": "Spieler von der {type}-Warteliste entfernt: {user}",
        "en": "Player removed from the {type} waitlist: {user}",
    },
    # ── Tentative ("Vorläufig") sign-ups ──
    "button.tentative": {
        "de": "Vorläufig",
        "en": "Tentative",
    },
    "embed.tentative_label": {
        "de": "🤔 Vorläufig – {type} ({count})",
        "en": "🤔 Tentative – {type} ({count})",
    },
    "player.tentative_registered": {
        "de": "🤔 Du bist **vorläufig** angemeldet ({type}{role_suffix}). Du kannst jederzeit fest zusagen (**Anmelden**) oder dich abmelden.",
        "en": "🤔 You are signed up as **tentative** ({type}{role_suffix}). You can confirm any time (**Register**) or withdraw.",
    },
    "player.tentative_switched": {
        "de": "🤔 Du bist jetzt **vorläufig** angemeldet ({type}{role_suffix}). Dein Squad-Platz wurde freigegeben.",
        "en": "🤔 You are now **tentative** ({type}{role_suffix}). Your squad seat has been freed.",
    },
    "player.tentative_removed": {
        "de": "✅ Deine vorläufige Anmeldung wurde entfernt.",
        "en": "✅ Your tentative sign-up has been removed.",
    },
    "player.tentative_switch_title": {
        "de": "Zu vorläufig wechseln",
        "en": "Switch to tentative",
    },
    "player.tentative_switch_confirm": {
        "de": "Du bist aktuell fest in **{squad}** angemeldet. Möchtest du zu **vorläufig** wechseln? Dein Squad-Platz wird freigegeben – Squad-Typ und Rolle werden übernommen.",
        "en": "You are currently firmly registered in **{squad}**. Switch to **tentative**? Your squad seat will be freed – your squad type and role are carried over.",
    },
    "player.tentative_switch_waitlist_confirm": {
        "de": "Du stehst aktuell auf der **{type}**-Warteliste. Möchtest du zu **vorläufig** wechseln? Dein Wartelistenplatz wird freigegeben.",
        "en": "You are currently on the **{type}** waitlist. Switch to **tentative**? Your waitlist spot will be freed.",
    },
    "player.tentative_unregister_confirm": {
        "de": "Möchtest du deine **vorläufige** Anmeldung wirklich entfernen?",
        "en": "Do you really want to remove your **tentative** sign-up?",
    },
    "log.player_tentative": {
        "de": "Spieler vorläufig angemeldet: {user} ({type}{role_suffix})",
        "en": "Player signed up tentatively: {user} ({type}{role_suffix})",
    },
    "log.player_tentative_removed": {
        "de": "Vorläufige Anmeldung entfernt: {user}",
        "en": "Tentative sign-up removed: {user}",
    },
    "embed.declined_label": {
        "de": "🚫 Abgemeldet ({count})",
        "en": "🚫 Declined ({count})",
    },
    "embed.more_entries": {
        "de": "+{count} weitere",
        "en": "+{count} more",
    },
    "player.declined_added": {
        "de": "🚫 Du wurdest als **abgemeldet** eingetragen. Klicke erneut auf **Abmelden**, um das rückgängig zu machen.",
        "en": "🚫 You've been marked as **not attending**. Click **Decline** again to undo.",
    },
    "player.declined_removed": {
        "de": "✅ Deine Abmeldung wurde zurückgenommen.",
        "en": "✅ Your decline has been withdrawn.",
    },
    "log.player_declined": {
        "de": "🚫 {user} hat sich abgemeldet.",
        "en": "🚫 {user} declined.",
    },
    "log.player_declined_removed": {
        "de": "{user} hat die Abmeldung zurückgenommen.",
        "en": "{user} withdrew their decline.",
    },
    "admin.player_remove_tentative_count": {
        "de": "🤔 {n} vorläufige Anmeldung(en) entfernt.",
        "en": "🤔 Removed {n} tentative sign-up(s).",
    },
    # ── Organizer: notify tentative players ──
    "button.notify_tentative": {
        "de": "Vorläufige fragen",
        "en": "Ask tentatives",
    },
    "tentative.notify_choose": {
        "de": "Wie möchtest du die vorläufig angemeldeten Spieler fragen, ob sie teilnehmen?",
        "en": "How do you want to ask the tentative players whether they'll join?",
    },
    "tentative.select_choose": {
        "de": "Wen möchtest du fragen? Wähle einzelne Vorläufige aus – oder nutze „Alle fragen“.",
        "en": "Whom do you want to ask? Pick individual tentatives – or use “Ask all”.",
    },
    "tentative.select_users_placeholder": {
        "de": "Vorläufige auswählen…",
        "en": "Select tentative players…",
    },
    "tentative.notify_all_button": {
        "de": "Alle fragen",
        "en": "Ask all",
    },
    "tentative.notify_thread_button": {
        "de": "🧵 Im Thread fragen",
        "en": "🧵 Ask in a thread",
    },
    "tentative.thread_type_choose": {
        "de": "Öffentlicher oder privater Thread?",
        "en": "Public or private thread?",
    },
    "tentative.notify_thread_public_button": {
        "de": "🌐 Öffentlicher Thread",
        "en": "🌐 Public thread",
    },
    "tentative.notify_thread_private_button": {
        "de": "🔒 Privater Thread",
        "en": "🔒 Private thread",
    },
    "tentative.notify_dm_button": {
        "de": "✉️ Per DM fragen",
        "en": "✉️ Ask via DM",
    },
    "tentative.none": {
        "de": "Es gibt aktuell keine vorläufig angemeldeten Spieler.",
        "en": "There are currently no tentative players.",
    },
    "tentative.thread_name": {
        "de": "Vorläufige – {name}",
        "en": "Tentative – {name}",
    },
    "tentative.thread_text": {
        "de": "{mentions}\nMöchtet ihr beim Event **{name}** nun fest teilnehmen? Bitte bestätigt eure Teilnahme über den **Anmelden**-Button am Event ({url}) – oder meldet euch mit **Abmelden** ab.",
        "en": "{mentions}\nWould you like to firmly join **{name}**? Please confirm via the **Register** button on the event ({url}) – or withdraw with **Decline**.",
    },
    "tentative.dm_text": {
        "de": "Hi! Du bist beim Event **{name}** vorläufig angemeldet. Möchtest du nun fest teilnehmen? Bestätige über den **Anmelden**-Button am Event: {url}",
        "en": "Hi! You are tentatively signed up for **{name}**. Would you like to firmly join? Confirm via the **Register** button on the event: {url}",
    },
    "tentative.notify_thread_done": {
        "de": "✅ {count} vorläufige Spieler im Thread benachrichtigt: {thread}",
        "en": "✅ Notified {count} tentative players in the thread: {thread}",
    },
    "tentative.notify_dm_done": {
        "de": "✅ {ok} vorläufige Spieler per DM benachrichtigt{failed_suffix}.",
        "en": "✅ Notified {ok} tentative players via DM{failed_suffix}.",
    },
    "tentative.notify_dm_failed_suffix": {
        "de": " ({n} nicht erreichbar – DMs blockiert)",
        "en": " ({n} unreachable – DMs blocked)",
    },
    "tentative.notify_error": {
        "de": "⚠️ Konnte die Benachrichtigung nicht senden: {error}",
        "en": "⚠️ Could not send the notification: {error}",
    },
    "log.tentative_notified_thread": {
        "de": "Vorläufige im Thread benachrichtigt: {count} ({name})",
        "en": "Tentative players notified in thread: {count} ({name})",
    },
    "log.tentative_notified_dm": {
        "de": "Vorläufige per DM benachrichtigt: {ok} ok, {failed} fehlgeschlagen ({name})",
        "en": "Tentative players notified via DM: {ok} ok, {failed} failed ({name})",
    },
    # Shared notify-wizard strings (used by both the tentative and the
    # "confirm registered" flow). The recipient picker chunks entries into
    # multiple 25-option selects, so it needs a confirm button + range label.
    "tentative.notify_select_confirm": {
        "de": "Weiter",
        "en": "Continue",
    },
    "tentative.notify_select_empty": {
        "de": "Bitte wähle zuerst mindestens einen Empfänger aus – oder nutze „Alle fragen“.",
        "en": "Please select at least one recipient first – or use “Ask all”.",
    },
    "tentative.notify_select_range": {
        "de": "Auswahl {a}–{b}",
        "en": "Selection {a}–{b}",
    },
    # "Angemeldete fragen" — remind firmly-registered players to confirm/withdraw.
    "button.notify_registered": {
        "de": "Angemeldete fragen",
        "en": "Ask registered",
    },
    "confirm.none": {
        "de": "Es sind aktuell keine Spieler fest angemeldet.",
        "en": "There are currently no registered players.",
    },
    "confirm.select_choose": {
        "de": "Wen möchtest du erinnern? Wähle einzelne Angemeldete aus – oder nutze „Alle fragen“.",
        "en": "Whom do you want to remind? Pick individual registered players – or use “Ask all”.",
    },
    "confirm.notify_choose": {
        "de": "Wie möchtest du die angemeldeten Spieler an ihre Teilnahme erinnern?",
        "en": "How do you want to remind the registered players about their attendance?",
    },
    "confirm.thread_name": {
        "de": "Teilnahme-Check – {name}",
        "en": "Attendance check – {name}",
    },
    "confirm.thread_text": {
        "de": "{mentions}\nErinnerung: Ihr seid beim Event **{name}** angemeldet. Seid ihr wirklich dabei? Falls du doch nicht kannst, melde dich bitte über den **Abmelden**-Button am Event ({url}) ab.",
        "en": "{mentions}\nReminder: you are registered for **{name}**. Are you really attending? If you can't make it, please withdraw via the **Decline** button on the event ({url}).",
    },
    "confirm.dm_text": {
        "de": "Hi! Erinnerung: Du bist beim Event **{name}** angemeldet. Bist du wirklich dabei? Falls du doch nicht kannst, melde dich bitte über den **Abmelden**-Button am Event ab: {url}",
        "en": "Hi! Reminder: you are registered for **{name}**. Are you really attending? If you can't make it, please withdraw via the **Decline** button on the event: {url}",
    },
    "confirm.notify_thread_done": {
        "de": "✅ {count} angemeldete Spieler im Thread erinnert: {thread}",
        "en": "✅ Reminded {count} registered players in the thread: {thread}",
    },
    "confirm.notify_dm_done": {
        "de": "✅ {ok} angemeldete Spieler per DM erinnert{failed_suffix}.",
        "en": "✅ Reminded {ok} registered players via DM{failed_suffix}.",
    },
    "log.confirm_notified_thread": {
        "de": "Angemeldete im Thread erinnert: {count} ({name})",
        "en": "Registered players reminded in thread: {count} ({name})",
    },
    "log.confirm_notified_dm": {
        "de": "Angemeldete per DM erinnert: {ok} ok, {failed} fehlgeschlagen ({name})",
        "en": "Registered players reminded via DM: {ok} ok, {failed} failed ({name})",
    },
    "button.unregister": {
        "de": "Abmelden",
        "en": "Decline",
    },
    "button.admin": {
        "de": "Admin",
        "en": "Admin",
    },
    "button.ics": {
        "de": "Kalender",
        "en": "Calendar",
    },

    # ── ICS calendar export ───────────────────────────────────────────────
    "ics.delivered": {
        "de": "📅 Hier ist die Kalender-Datei für **{name}**. Importiere sie in deinen Kalender.",
        "en": "📅 Here's the calendar file for **{name}**. Import it into your calendar.",
    },
    "ics.error.invalid_datetime": {
        "de": "❌ Ungültiges Event-Datum, Kalender-Datei kann nicht erstellt werden.",
        "en": "❌ Invalid event date/time — cannot build the calendar file.",
    },

    # ── Info ──────────────────────────────────────────────────────────────
    "info.not_registered": {
        "de": "Du bist nicht angemeldet.",
        "en": "You are not registered.",
    },

    # ── Admin ─────────────────────────────────────────────────────────────
    "admin.title": {
        "de": "Admin-Aktionen",
        "en": "Admin actions",
    },
    "admin.add_squad": {
        "de": "Squad hinzufügen",
        "en": "Add squad",
    },
    "admin.add_player": {
        "de": "Spieler hinzufügen",
        "en": "Add player",
    },
    "admin.remove_player": {
        "de": "Spieler entfernen",
        "en": "Remove player",
    },
    "admin.pick_user": {
        "de": "Benutzer auswählen",
        "en": "Pick user",
    },
    "admin.pick_player_and_type": {
        "de": "Wähle Spieler und Squad-Typ zum Hinzufügen.",
        "en": "Pick users and a squad type to add.",
    },
    "admin.pick_player_to_remove": {
        "de": "Wähle Spieler zum Entfernen.",
        "en": "Pick players to remove.",
    },
    "admin.player_add_registered_count": {
        "de": "✅ {n} Spieler als {type}{role_suffix} registriert.",
        "en": "✅ Registered {n} players as {type}{role_suffix}.",
    },
    "admin.player_add_waitlisted_count": {
        "de": "⏳ {n} Spieler auf die Warteliste gesetzt.",
        "en": "⏳ Added {n} players to the waitlist.",
    },
    "admin.player_add_already_count": {
        "de": "⚠️ {n} Spieler waren bereits registriert und wurden übersprungen.",
        "en": "⚠️ {n} players were already registered and were skipped.",
    },
    "admin.player_remove_count": {
        "de": "✅ {n} Spieler entfernt.",
        "en": "✅ Removed {n} players.",
    },
    "admin.player_remove_waitlist_count": {
        "de": "✅ {n} Spieler von der Warteliste entfernt.",
        "en": "✅ Removed {n} players from the waitlist.",
    },
    "admin.player_remove_missing_count": {
        "de": "⚠️ {n} Spieler waren nicht registriert und wurden übersprungen.",
        "en": "⚠️ {n} players were not registered and were skipped.",
    },
    "admin.add_caster": {
        "de": "Caster hinzufügen",
        "en": "Add caster",
    },
    "admin.remove_squad": {
        "de": "Squad entfernen",
        "en": "Remove squad",
    },
    "admin.remove_caster": {
        "de": "Caster entfernen",
        "en": "Remove caster",
    },
    "admin.edit_event": {
        "de": "Event bearbeiten",
        "en": "Edit event",
    },
    "admin.delete_event": {
        "de": "Event löschen",
        "en": "Delete event",
    },
    "admin.open_registration": {
        "de": "Anmeldung öffnen",
        "en": "Open registration",
    },
    "admin.close_registration": {
        "de": "Anmeldung schließen",
        "en": "Close registration",
    },
    "admin.consolidate_squads": {
        "de": "Squads zusammenlegen",
        "en": "Consolidate squads",
    },
    "admin.edit_squads": {
        "de": "Squads bearbeiten",
        "en": "Edit squads",
    },
    "admin.no_squads": {
        "de": "Keine Squads vorhanden.",
        "en": "No squads available.",
    },
    "admin.no_casters": {
        "de": "Keine Caster vorhanden.",
        "en": "No casters available.",
    },
    "admin.select_rep_user": {
        "de": "Vertreter auswählen",
        "en": "Select representative",
    },
    "admin.selected_rep_user": {
        "de": "👤 Vertreter: **{user}**",
        "en": "👤 Representative: **{user}**",
    },
    "admin.select_squad_remove": {
        "de": "Wähle das Squad, das entfernt werden soll:",
        "en": "Select the squad to remove:",
    },
    "admin.select_caster_remove": {
        "de": "Wähle den Caster, der entfernt werden soll:",
        "en": "Select the caster to remove:",
    },

    # ── Log ───────────────────────────────────────────────────────────────
    "log.event_created": {
        "de": "Event erstellt: '{name}' am {date} um {time} durch {user}. {reg_info}",
        "en": "Event created: '{name}' on {date} at {time} by {user}. {reg_info}",
    },
    "log.event_created_settings_title": {
        "de": "Event-Einstellungen: {name}",
        "en": "Event settings: {name}",
    },
    "log.event_deleted": {
        "de": "Event gelöscht: {user} hat das Event '{name}' gelöscht",
        "en": "Event deleted: {user} deleted the event '{name}'",
    },
    "log.event_expired": {
        "de": "Event '{name}' ist automatisch abgelaufen.",
        "en": "Event '{name}' expired automatically.",
    },
    "log.squad_registered": {
        "de": "Squad angemeldet: {user} hat Squad '{squad}' ({type}, {size} Spieler) angemeldet",
        "en": "Squad registered: {user} registered squad '{squad}' ({type}, {size} players)",
    },
    "log.squad_waitlisted": {
        "de": "Squad auf Warteliste: {user} hat Squad '{squad}' auf Warteliste gesetzt",
        "en": "Squad waitlisted: {user} put squad '{squad}' on waitlist",
    },
    "log.squad_type_full_waitlisted": {
        "de": "Squad auf Warteliste ({type}-Plätze voll): {user} hat Squad '{squad}' auf Warteliste gesetzt",
        "en": "Squad waitlisted ({type} slots full): {user} put squad '{squad}' on waitlist",
    },
    "log.squad_unregistered": {
        "de": "Squad abgemeldet: {user} hat Squad '{squad}' abgemeldet (freigegebene Slots: {freed})",
        "en": "Squad unregistered: {user} unregistered squad '{squad}' (freed slots: {freed})",
    },
    "log.squad_moved": {
        "de": "Squad nachgerückt: '{squad}' ({size} Spieler) von der Warteliste ins Event",
        "en": "Squad promoted: '{squad}' ({size} players) moved from waitlist into event",
    },
    "log.caster_registered": {
        "de": "Caster angemeldet: {user} ({uid})",
        "en": "Caster registered: {user} ({uid})",
    },
    "log.caster_stream_link": {
        "de": "Caster-Stream-Link: {user} ({uid}) → {url}",
        "en": "Caster stream link: {user} ({uid}) → {url}",
    },
    "log.caster_unregistered": {
        "de": "Caster abgemeldet: {user} ({uid})",
        "en": "Caster unregistered: {user} ({uid})",
    },
    "log.caster_moved": {
        "de": "Caster nachgerückt: {name} ({uid})",
        "en": "Caster promoted: {name} ({uid})",
    },
    "log.reg_opened": {
        "de": "Registrierung geöffnet für Event '{name}'",
        "en": "Registration opened for event '{name}'",
    },
    "log.reg_closed": {
        "de": "Event geschlossen: {user} hat die Anmeldungen für '{name}' geschlossen",
        "en": "Event closed: {user} closed registration for '{name}'",
    },
    "log.squads_consolidated": {
        "de": "Squads für '{name}' zusammengelegt ({count} entfernt)",
        "en": "Squads consolidated for '{name}' ({count} removed)",
    },
    "log.player_squad_moved": {
        "de": "Spieler verschoben: {user} {from_squad} → {squad} (durch {admin})",
        "en": "Player moved: {user} {from_squad} → {squad} (by {admin})",
    },
    "log.player_squad_swapped": {
        "de": "Spieler getauscht: {user} ({from_squad}) ⇄ {other} ({squad}) (durch {admin})",
        "en": "Players swapped: {user} ({from_squad}) ⇄ {other} ({squad}) (by {admin})",
    },
    "log.channel_set": {
        "de": "Event-Channel gesetzt: {user} hat Channel '#{channel}' festgelegt",
        "en": "Event channel set: {user} set channel '#{channel}'",
    },
    "log.bot_started": {
        "de": "**Event-Bot gestartet** als `{bot_name}`",
        "en": "**Event Bot started** as `{bot_name}`",
    },

    # ── Edit flow ─────────────────────────────────────────────────────────
    "edit.title": {
        "de": "Event bearbeiten",
        "en": "Edit event",
    },
    "edit.select_property": {
        "de": "Gib die Nummer der Eigenschaft ein, die du ändern möchtest:",
        "en": "Enter the number of the property you want to change:",
    },
    "edit.footer_hint": {
        "de": "Gib eine Zahl ein · 'abbrechen' zum Zurückkehren",
        "en": "Enter a number · 'cancel' to go back",
    },
    "edit.cancel_word": {
        "de": "abbrechen",
        "en": "cancel",
    },
    "edit.not_set": {
        "de": "Nicht gesetzt",
        "en": "Not set",
    },
    "edit.current_value": {
        "de": "Aktueller Wert: `{value}`",
        "en": "Current value: `{value}`",
    },
    "edit.enter_new_value": {
        "de": "Gib den neuen Wert ein:",
        "en": "Enter the new value:",
    },
    "edit.invalid_number": {
        "de": "Ungültige Eingabe. Bitte gib eine Zahl zwischen 1 und {max} ein.",
        "en": "Invalid input. Please enter a number between 1 and {max}.",
    },
    "edit.confirm_change": {
        "de": "Änderung bestätigen?",
        "en": "Confirm change?",
    },
    "edit.old_value": {
        "de": "Alter Wert",
        "en": "Old value",
    },
    "edit.new_value": {
        "de": "Neuer Wert",
        "en": "New value",
    },
    "edit.applied": {
        "de": "Änderung angewendet!",
        "en": "Change applied!",
    },
    "edit.edit_more_question": {
        "de": "Möchtest du eine weitere Eigenschaft ändern?",
        "en": "Would you like to change another property?",
    },
    "edit.yes_more": {
        "de": "Ja, weitere Eigenschaft",
        "en": "Yes, another property",
    },
    "edit.no_done": {
        "de": "Nein, fertig",
        "en": "No, done",
    },
    "edit.finished": {
        "de": "Bearbeitung abgeschlossen.",
        "en": "Editing complete.",
    },
    "edit.dm_sent": {
        "de": "Ich habe dir eine Direktnachricht geschickt. Bitte bearbeite das Event dort.",
        "en": "I sent you a direct message. Please edit the event there.",
    },
    "edit.dm_open_link": {
        "de": "Zum Bearbeitungsdialog springen",
        "en": "Open the edit dialog",
    },
    "edit.dm_blocked": {
        "de": "Ich kann dir keine Direktnachricht senden. Bitte aktiviere DMs von Server-Mitgliedern.",
        "en": "I cannot send you a direct message. Please enable DMs from server members.",
    },
    "edit.active_session": {
        "de": "Du hast bereits eine aktive Bearbeitungssitzung in deinen DMs.",
        "en": "You already have an active editing session in your DMs.",
    },
    "edit.property.name": {
        "de": "1. Event-Name",
        "en": "1. Event name",
    },
    "edit.property.date": {
        "de": "2. Datum (TT.MM.JJJJ)",
        "en": "2. Date (DD.MM.YYYY)",
    },
    "edit.property.time": {
        "de": "3. Uhrzeit (HH:MM)",
        "en": "3. Time (HH:MM)",
    },
    "edit.property.description": {
        "de": "4. Beschreibung",
        "en": "4. Description",
    },
    "edit.property.server_max": {
        "de": "5. Server max. Spieler",
        "en": "5. Server max players",
    },
    "edit.property.max_casters": {
        "de": "6. Max. Caster-Plätze",
        "en": "6. Max caster slots",
    },
    "edit.property.max_vehicles": {
        "de": "7. Max. Fahrzeug-Squads (0 = deaktiviert)",
        "en": "7. Max vehicle squads (0 = disabled)",
    },
    "edit.property.max_helis": {
        "de": "8. Max. Heli-Squads (0 = deaktiviert)",
        "en": "8. Max heli squads (0 = disabled)",
    },
    "edit.property.infantry_size": {
        "de": "9. Infanterie-Squadgröße",
        "en": "9. Infantry squad size",
    },
    "edit.property.vehicle_size": {
        "de": "10. Fahrzeug-Squadgröße",
        "en": "10. Vehicle squad size",
    },
    "edit.property.heli_size": {
        "de": "11. Heli-Squadgröße",
        "en": "11. Heli squad size",
    },
    "edit.property.max_squads_user": {
        "de": "12. Max. Squads pro Spieler",
        "en": "12. Max squads per player",
    },
    "edit.property.reminder": {
        "de": "13. Erinnerung (Min., 0=aus)",
        "en": "13. Reminder (min, 0=off)",
    },
    "edit.property.reg_start": {
        "de": "14. Registrierungsstart",
        "en": "14. Registration start",
    },
    "edit.property.image": {
        "de": "15. Event-Bild (URL)",
        "en": "15. Event image (URL)",
    },
    "edit.image_hint": {
        "de": "Sende eine HTTPS-URL oder lade ein Bild hoch. Sende 'leer' zum Entfernen.",
        "en": "Send an HTTPS URL or upload an image. Send 'empty' to remove.",
    },
    "edit.invalid_url": {
        "de": "Ungültige URL. Bitte sende eine gültige HTTPS-URL oder lade ein Bild hoch.",
        "en": "Invalid URL. Please send a valid HTTPS URL or upload an image.",
    },
    "edit.invalid_date": {
        "de": "Ungültiges Datum. Bitte verwende das Format TT.MM.JJJJ.",
        "en": "Invalid date. Please use the format DD.MM.YYYY.",
    },
    "edit.invalid_time": {
        "de": "Ungültige Uhrzeit. Bitte verwende das Format HH:MM.",
        "en": "Invalid time. Please use the format HH:MM.",
    },
    "edit.invalid_integer": {
        "de": "Ungültige Eingabe. Bitte gib eine positive ganze Zahl ein.",
        "en": "Invalid input. Please enter a positive integer.",
    },
    "edit.cannot_disable_type_with_entries": {
        "de": "Du kannst {type} nicht auf 0 setzen, solange Squads oder Wartelisten-Einträge dieses Typs existieren. Bitte entferne sie zuerst.",
        "en": "Cannot set {type} to 0 while squads or waitlist entries of this type still exist. Remove them first.",
    },
    "edit.recalculated": {
        "de": "Spieler-Slots neu berechnet: {slots}",
        "en": "Player slots recalculated: {slots}",
    },
    "edit.timeout": {
        "de": "Ich bin mir nicht sicher, wohin du gegangen bist. Wir können es später erneut versuchen.",
        "en": "I'm not sure where you went. We can try again later.",
    },
    "edit.cancel_hint": {
        "de": "'abbrechen' zum Zurückkehren",
        "en": "'cancel' to go back",
    },
    "edit.confirm_prompt": {
        "de": "1 Ja\n2 Nein",
        "en": "1 Yes\n2 No",
    },
    "edit.edit_more_prompt": {
        "de": "1 Nein, ich bin fertig\n2 Ja, ich möchte weiter bearbeiten",
        "en": "1 No, I'm done\n2 Yes, I want to continue editing",
    },
    "edit.updated": {
        "de": "Das Event wurde aktualisiert! [Klicke hier um das Event anzusehen.]({link})",
        "en": "The event has been updated! [Click here to view the event.]({link})",
    },
    "edit.reg_start_hint": {
        "de": "Format: TT.MM.JJJJ HH:MM, oder 'sofort'/'now', oder 'leer'/'empty' zum Entfernen",
        "en": "Format: DD.MM.YYYY HH:MM, or 'now'/'sofort', or 'empty'/'leer' to remove",
    },
    "edit.description_hint": {
        "de": "Sende die neue Beschreibung, oder 'leer'/'empty' zum Entfernen.",
        "en": "Send the new description, or 'empty'/'leer' to remove.",
    },
    "edit.image_removed": {
        "de": "Event-Bild entfernt.",
        "en": "Event image removed.",
    },
    "edit.group.general": {
        "de": "Allgemein",
        "en": "General",
    },
    "edit.group.squad_config": {
        "de": "Squad-Konfiguration",
        "en": "Squad configuration",
    },
    "edit.group.extras": {
        "de": "Registrierung & Extras",
        "en": "Registration & extras",
    },
    "edit.property.recurrence": {
        "de": "16. Wiederholung",
        "en": "16. Recurrence",
    },
    "edit.recurrence.prompt": {
        "de": (
            "Wie oft soll das Event wiederholt werden?\n"
            "`1` Nie\n"
            "`2` Alle X Minuten\n"
            "`3` Alle X Stunden\n"
            "`4` Alle X Tage\n"
            "`5` Alle X Wochen (1 = wöchentlich, 2 = zweiwöchentlich)\n"
            "`6` Jeden Monat\n"
            "`7` Am ersten {day} des nächsten Monats\n"
            "`8` Am vierten {day} des nächsten Monats\n"
            "`9` Am letzten {day} des nächsten Monats\n"
            "`10` Bestimmtes Datum (einmalig)\n"
            "`11` Bestimmte Wochentage (z.B. Mo, Mi, Fr)\n"
            "`12` Bestimmte Tage im Monat (z.B. 1, 15)"
        ),
        "en": (
            "How often should the event be repeated?\n"
            "`1` Never\n"
            "`2` Every X minutes\n"
            "`3` Every X hours\n"
            "`4` Every X days\n"
            "`5` Every X weeks (1 = weekly, 2 = biweekly)\n"
            "`6` Every month\n"
            "`7` First {day} of next month\n"
            "`8` Fourth {day} of next month\n"
            "`9` Last {day} of next month\n"
            "`10` Specific date (one-shot)\n"
            "`11` Specific weekdays (e.g. Mon, Wed, Fri)\n"
            "`12` Specific days of month (e.g. 1, 15)"
        ),
    },
    "edit.recurrence.minutes.prompt": {
        "de": "Alle wie viele Minuten soll das Event wiederholt werden? (ganze Zahl ≥ 1)",
        "en": "Every how many minutes should the event repeat? (integer ≥ 1)",
    },
    "edit.recurrence.hours.prompt": {
        "de": "Alle wie viele Stunden soll das Event wiederholt werden? (ganze Zahl ≥ 1)",
        "en": "Every how many hours should the event repeat? (integer ≥ 1)",
    },
    "edit.recurrence.days.prompt": {
        "de": "Alle wie viele Tage soll das Event wiederholt werden? (ganze Zahl ≥ 1)",
        "en": "Every how many days should the event repeat? (integer ≥ 1)",
    },
    "edit.recurrence.weeks.prompt": {
        "de": "Alle wie viele Wochen soll das Event wiederholt werden? (ganze Zahl ≥ 1)",
        "en": "Every how many weeks should the event repeat? (integer ≥ 1)",
    },
    "edit.recurrence.specific_date.prompt": {
        "de": "Gib das Datum ein im Format `TT.MM.JJJJ HH:MM` (Uhrzeit optional, Standard = Startzeit des aktuellen Events).",
        "en": "Enter the date as `DD.MM.YYYY HH:MM` (time optional, defaults to the current event's start time).",
    },
    "edit.recurrence.weekdays.prompt": {
        "de": "Gib die Wochentage als Zahlen ein (1=Mo, 2=Di, 3=Mi, 4=Do, 5=Fr, 6=Sa, 7=So), getrennt durch Komma. Beispiel: `1,3,5`",
        "en": "Enter weekdays as numbers (1=Mon, 2=Tue, 3=Wed, 4=Thu, 5=Fri, 6=Sat, 7=Sun), separated by commas. Example: `1,3,5`",
    },
    "edit.recurrence.month_days.prompt": {
        "de": "Gib die Tage des Monats (1–31) ein, getrennt durch Komma. Beispiel: `1,15`",
        "en": "Enter days of the month (1–31), separated by commas. Example: `1,15`",
    },
    "edit.recurrence.invalid": {
        "de": "Ungültige Auswahl. Bitte wähle eine der angezeigten Optionen.",
        "en": "Invalid selection. Please pick one of the listed options.",
    },
    "edit.recurrence.invalid_weekdays": {
        "de": "Ungültige Eingabe. Bitte gib Zahlen zwischen 1 und 7 ein, getrennt durch Komma.",
        "en": "Invalid input. Please enter numbers between 1 and 7 separated by commas.",
    },
    "edit.recurrence.invalid_month_days": {
        "de": "Ungültige Eingabe. Bitte gib Zahlen zwischen 1 und 31 ein, getrennt durch Komma.",
        "en": "Invalid input. Please enter numbers between 1 and 31 separated by commas.",
    },
    "edit.recurrence.invalid_specific_date": {
        "de": "Ungültiges Datum. Format: `TT.MM.JJJJ` oder `TT.MM.JJJJ HH:MM`.",
        "en": "Invalid date. Format: `DD.MM.YYYY` or `DD.MM.YYYY HH:MM`.",
    },
    "edit.recurrence.error.no_next": {
        "de": "Die Regel ergibt keine weitere Wiederholung. Bitte passe sie an.",
        "en": "The rule produces no further occurrence. Please adjust it.",
    },
    "edit.recurrence.error.next_before_spawn": {
        "de": "Die nächste Wiederholung würde vor dem Ende des aktuellen Events (inkl. Verzögerung) stattfinden. Wähle ein längeres Intervall, verkürze die Verzögerung oder das Event.",
        "en": "The next occurrence would be scheduled before the current event ends (plus spawn delay). Choose a longer interval, shorten the delay, or shorten the event.",
    },
    "edit.recurrence.display.never": {
        "de": "Nie",
        "en": "Never",
    },
    "edit.recurrence.display.every_minutes": {
        "de": "Alle {n} Minuten",
        "en": "Every {n} minutes",
    },
    "edit.recurrence.display.every_hours": {
        "de": "Alle {n} Stunden",
        "en": "Every {n} hours",
    },
    "edit.recurrence.display.every_days": {
        "de": "Alle {n} Tage",
        "en": "Every {n} days",
    },
    "edit.recurrence.display.every_weeks": {
        "de": "Alle {n} Wochen",
        "en": "Every {n} weeks",
    },
    "edit.recurrence.display.every_month": {
        "de": "Jeden Monat",
        "en": "Every month",
    },
    "edit.recurrence.display.first_weekday": {
        "de": "Am 1. {day} des nächsten Monats",
        "en": "On the 1st {day} of next month",
    },
    "edit.recurrence.display.fourth_weekday": {
        "de": "Am 4. {day} des nächsten Monats",
        "en": "On the 4th {day} of next month",
    },
    "edit.recurrence.display.last_weekday": {
        "de": "Am letzten {day} des nächsten Monats",
        "en": "On the last {day} of next month",
    },
    "edit.recurrence.display.specific_date": {
        "de": "Einmalig am {date}",
        "en": "One-shot on {date}",
    },
    "edit.recurrence.display.specific_weekdays": {
        "de": "Wochentags: {days}",
        "en": "Weekdays: {days}",
    },
    "edit.recurrence.display.specific_month_days": {
        "de": "Tage im Monat: {days}",
        "en": "Days of month: {days}",
    },
    "edit.property.duration": {
        "de": "17. Eventdauer",
        "en": "17. Duration",
    },
    "edit.property.spawn_offset": {
        "de": "18. Folge-Event erstellen nach",
        "en": "18. Recreate next event after",
    },
    "edit.property.player_roles_enabled": {
        "de": "21. Rollenauswahl bei Anmeldung",
        "en": "21. Role selection at registration",
    },
    "edit.property.dont_waste_slots": {
        "de": "22. Slots nicht verschwenden (größere Squads)",
        "en": "22. Don't waste slots (bigger squads)",
    },
    "edit.property.dont_waste_sizes": {
        "de": "23. Erlaubte Übergrößen (leer = alle)",
        "en": "23. Allowed oversized sizes (empty = all)",
    },
    "edit.sizes_all": {
        "de": "Alle",
        "en": "All",
    },
    "edit.invalid_size_list": {
        "de": "Ungültige Eingabe. Verwende kommagetrennte Zahlen (z. B. 7, 8) — oder leer für alle Übergrößen.",
        "en": "Invalid input. Use comma-separated numbers (e.g. 7, 8) — or empty for all oversized sizes.",
    },
    "edit.size_list_hint": {
        "de": "Kommagetrennte Größen, z. B. „7, 8“. Leer = alle Übergrößen erlaubt.",
        "en": "Comma-separated sizes, e.g. \"7, 8\". Empty = all oversized sizes allowed.",
    },
    "edit.dont_waste_sizes_invalid": {
        "de": "Ungültige Größen: erlaubt sind nur Werte über der Basisgröße ({base}) bis maximal {max}.",
        "en": "Invalid sizes: only values above the base size ({base}) up to {max} are allowed.",
    },
    "edit.squad_size_max": {
        "de": "Ungültiger Wert: Squads können maximal {max} Spieler beherbergen.",
        "en": "Invalid value: squads can hold at most {max} players.",
    },
    "edit.dont_waste_max_size": {
        "de": "Diese Option kann nicht aktiviert werden: Squads können maximal {max} Spieler beherbergen — bei Squad-Größe {size} sind keine größeren Squads möglich.",
        "en": "This option cannot be enabled: squads can hold at most {max} players — with squad size {size} no bigger squads are possible.",
    },
    "edit.dont_waste_no_unused": {
        "de": "Diese Option kann nicht aktiviert werden: Bei der aktuellen Konfiguration gibt es keine ungenutzten Slots.",
        "en": "This option cannot be enabled: with the current configuration there are no unused slots.",
    },
    "edit.property.dont_waste_max": {
        "de": "24. Max. übergroße Squads (leer/0 = unbegrenzt)",
        "en": "24. Max. oversized squads (empty/0 = unlimited)",
    },
    "edit.property.caster_stream_links": {
        "de": "25. Stream-Links für Caster",
        "en": "25. Stream links for casters",
    },
    "edit.max_unlimited": {
        "de": "Unbegrenzt",
        "en": "Unlimited",
    },
    "edit.dont_waste_max_invalid": {
        "de": "Ungültiger Wert: Übergroße Squads entstehen paarweise (eins pro Team) — die Obergrenze muss eine gerade Zahl ab 2 sein, oder 0 für unbegrenzt.",
        "en": "Invalid value: oversized squads come in pairs (one per team) — the cap must be an even number of at least 2, or 0 for unlimited.",
    },
    "edit.dont_waste_single_unused": {
        "de": "Diese Option kann nicht aktiviert werden: Es ist nur 1 Slot ungenutzt — übergroße Squads müssen immer in gleicher Anzahl (paarweise, eins pro Team) gebildet werden.",
        "en": "This option cannot be enabled: only 1 slot is unused — oversized squads must always come in equal numbers (in pairs, one per team).",
    },
    "edit.bool.enabled": {
        "de": "Aktiviert",
        "en": "Enabled",
    },
    "edit.bool.disabled": {
        "de": "Deaktiviert",
        "en": "Disabled",
    },
    "edit.bool_hint": {
        "de": "Antworte mit `aktiviert` / `deaktiviert` (oder `ja` / `nein`).",
        "en": "Reply with `enabled` / `disabled` (or `yes` / `no`).",
    },
    "edit.invalid_bool": {
        "de": "Ungültige Eingabe. Antworte mit `aktiviert` oder `deaktiviert`.",
        "en": "Invalid input. Reply with `enabled` or `disabled`.",
    },
    "edit.duration.prompt": {
        "de": (
            "Wie lange dauert das Event?\n"
            "`1` 30 Minuten\n"
            "`2` 1 Stunde\n"
            "`3` 2 Stunden\n"
            "`4` 4 Stunden\n"
            "`5` 6 Stunden\n"
            "`6` 8 Stunden\n"
            "`7` 12 Stunden\n"
            "`8` 24 Stunden"
        ),
        "en": (
            "How long does the event last?\n"
            "`1` 30 minutes\n"
            "`2` 1 hour\n"
            "`3` 2 hours\n"
            "`4` 4 hours\n"
            "`5` 6 hours\n"
            "`6` 8 hours\n"
            "`7` 12 hours\n"
            "`8` 24 hours"
        ),
    },
    "edit.spawn_offset.prompt": {
        "de": (
            "Wie lange nach dem Event-Ende soll das nächste Event erstellt werden?\n"
            "`1` 1 Minute\n"
            "`2` 5 Minuten\n"
            "`3` 10 Minuten\n"
            "`4` 30 Minuten\n"
            "`5` 1 Stunde\n"
            "`6` 6 Stunden\n"
            "`7` 1 Tag\n"
            "`8` 1 Woche"
        ),
        "en": (
            "How long after the event ends should the next event be created?\n"
            "`1` 1 minute\n"
            "`2` 5 minutes\n"
            "`3` 10 minutes\n"
            "`4` 30 minutes\n"
            "`5` 1 hour\n"
            "`6` 6 hours\n"
            "`7` 1 day\n"
            "`8` 1 week"
        ),
    },
    "edit.duration.display.30m": {"de": "30 Min", "en": "30 min"},
    "edit.duration.display.1h": {"de": "1 Std", "en": "1 h"},
    "edit.duration.display.2h": {"de": "2 Std", "en": "2 h"},
    "edit.duration.display.4h": {"de": "4 Std", "en": "4 h"},
    "edit.duration.display.6h": {"de": "6 Std", "en": "6 h"},
    "edit.duration.display.8h": {"de": "8 Std", "en": "8 h"},
    "edit.duration.display.12h": {"de": "12 Std", "en": "12 h"},
    "edit.duration.display.24h": {"de": "24 Std", "en": "24 h"},
    "edit.spawn_offset.display.1m": {"de": "1 Min", "en": "1 min"},
    "edit.spawn_offset.display.5m": {"de": "5 Min", "en": "5 min"},
    "edit.spawn_offset.display.10m": {"de": "10 Min", "en": "10 min"},
    "edit.spawn_offset.display.30m": {"de": "30 Min", "en": "30 min"},
    "edit.spawn_offset.display.1h": {"de": "1 Std", "en": "1 h"},
    "edit.spawn_offset.display.6h": {"de": "6 Std", "en": "6 h"},
    "edit.spawn_offset.display.1d": {"de": "1 Tag", "en": "1 day"},
    "edit.spawn_offset.display.1w": {"de": "1 Woche", "en": "1 week"},
    "edit.duration.display.custom": {"de": "{n} Min", "en": "{n} min"},
    "edit.spawn_offset.display.custom": {"de": "{n} Min", "en": "{n} min"},
    "edit.recurrence.weekday.0": {"de": "Mo", "en": "Mon"},
    "edit.recurrence.weekday.1": {"de": "Di", "en": "Tue"},
    "edit.recurrence.weekday.2": {"de": "Mi", "en": "Wed"},
    "edit.recurrence.weekday.3": {"de": "Do", "en": "Thu"},
    "edit.recurrence.weekday.4": {"de": "Fr", "en": "Fri"},
    "edit.recurrence.weekday.5": {"de": "Sa", "en": "Sat"},
    "edit.recurrence.weekday.6": {"de": "So", "en": "Sun"},
    "edit.recurrence.weekday_full.0": {"de": "Montag", "en": "Monday"},
    "edit.recurrence.weekday_full.1": {"de": "Dienstag", "en": "Tuesday"},
    "edit.recurrence.weekday_full.2": {"de": "Mittwoch", "en": "Wednesday"},
    "edit.recurrence.weekday_full.3": {"de": "Donnerstag", "en": "Thursday"},
    "edit.recurrence.weekday_full.4": {"de": "Freitag", "en": "Friday"},
    "edit.recurrence.weekday_full.5": {"de": "Samstag", "en": "Saturday"},
    "edit.recurrence.weekday_full.6": {"de": "Sonntag", "en": "Sunday"},

    # ── View-based DM editor (dropdown + Fertig/Done) ─────────────────────
    "edit.select_property_v2": {
        "de": "Wähle unten eine Eigenschaft aus, um sie zu ändern.",
        "en": "Choose a property from the dropdown below to change it.",
    },
    "edit.footer_hint_v2": {
        "de": "Eigenschaft wählen · „Fertig“ zum Beenden",
        "en": "Pick a property · “Done” to finish",
    },
    "edit.pick_property": {
        "de": "Eigenschaft auswählen…",
        "en": "Select a property…",
    },
    "edit.pick_value": {
        "de": "Wert auswählen…",
        "en": "Select a value…",
    },
    "edit.open_input": {
        "de": "Wert eingeben",
        "en": "Enter value",
    },
    "edit.input_label": {
        "de": "Neuer Wert",
        "en": "New value",
    },
    "edit.event_link": {
        "de": "Zum Event",
        "en": "Go to event",
    },
    "edit.updated_inline": {
        "de": "{prop} aktualisiert.",
        "en": "{prop} updated.",
    },
    "edit.required": {
        "de": "Dieses Feld darf nicht leer sein.",
        "en": "This field cannot be empty.",
    },
    "edit.image_send": {
        "de": "Bild senden / URL",
        "en": "Send image / URL",
    },
    "edit.image_clear": {
        "de": "Bild entfernen",
        "en": "Remove image",
    },
    "edit.image_waiting": {
        "de": "Sende jetzt ein Bild (Datei) oder füge eine HTTPS-URL ein. Du hast 5 Minuten Zeit.",
        "en": "Now send an image (file) or paste an HTTPS URL. You have 5 minutes.",
    },
    "edit.recurrence.field.interval": {
        "de": "Intervall (ganze Zahl ≥ 1)",
        "en": "Interval (integer ≥ 1)",
    },
    "edit.recurrence.field.date": {
        "de": "Datum: TT.MM.JJJJ HH:MM",
        "en": "Date: DD.MM.YYYY HH:MM",
    },
    "edit.recurrence.field.weekdays": {
        "de": "Wochentage, z.B. 1,3,5",
        "en": "Weekdays, e.g. 1,3,5",
    },
    "edit.recurrence.field.month_days": {
        "de": "Tage im Monat, z.B. 1,15",
        "en": "Days of month, e.g. 1,15",
    },
    "edit.recurrence.opt.never": {"de": "Nie", "en": "Never"},
    "edit.recurrence.opt.every_minutes": {"de": "Alle X Minuten", "en": "Every X minutes"},
    "edit.recurrence.opt.every_hours": {"de": "Alle X Stunden", "en": "Every X hours"},
    "edit.recurrence.opt.every_days": {"de": "Alle X Tage", "en": "Every X days"},
    "edit.recurrence.opt.every_weeks": {"de": "Alle X Wochen", "en": "Every X weeks"},
    "edit.recurrence.opt.every_month": {"de": "Jeden Monat", "en": "Every month"},
    "edit.recurrence.opt.first_weekday": {"de": "Erster {day} des nächsten Monats", "en": "First {day} of next month"},
    "edit.recurrence.opt.fourth_weekday": {"de": "Vierter {day} des nächsten Monats", "en": "Fourth {day} of next month"},
    "edit.recurrence.opt.last_weekday": {"de": "Letzter {day} des nächsten Monats", "en": "Last {day} of next month"},
    "edit.recurrence.opt.specific_date": {"de": "Bestimmtes Datum (einmalig)", "en": "Specific date (one-shot)"},
    "edit.recurrence.opt.specific_weekdays": {"de": "Bestimmte Wochentage", "en": "Specific weekdays"},
    "edit.recurrence.opt.specific_month_days": {"de": "Bestimmte Tage im Monat", "en": "Specific days of month"},

    # ── Per-register-type registration limits ────────────────────────────
    "limit.none": {
        "de": "Kein Limit",
        "en": "No limit",
    },
    "limit.prefix.regular": {
        "de": "Regulär",
        "en": "Regular",
    },
    "limit.prefix.early": {
        "de": "Vorab-Zugang",
        "en": "Early access",
    },
    "limit.squads_per_user": {
        "de": "{n} Squads/Nutzer",
        "en": "{n} squads/user",
    },
    "limit.squads_per_role": {
        "de": "{n} Squads/Rolle",
        "en": "{n} squads/role",
    },
    "percent.value": {
        "de": "{n}%",
        "en": "{n}%",
    },
    "wizard.slot_limits_title": {
        "de": "Slot-Limits — Registrierungskontingente",
        "en": "Slot Limits — Registration Quotas",
    },
    "wizard.slot_limits_desc": {
        "de": ("Optional Anmeldegruppe Limitierung.\n"
               "Caster zählen nie mit. Prozente beziehen sich nur auf die Spieler-Slots.\n"
               "• Vorab-Zugang-Rollen — max. % der Slots (alle Vorab-Rollen teilen sich diesen Anteil)\n"
               "• Vorab-Zugang-Rollen — max. Squads pro Rolle (Gesamtsumme je Rolle)\n"
               "• Reguläre Rollen — max. Squads pro Nutzer (Limit je Person)\n"
               "Lass einen Wert auf „Kein Limit“ oder überspringe für keine Begrenzung."),
        "en": ("Optionally registration group cap.\n"
               "Casters never count. Percentages are of the player slots only.\n"
               "• Early-access roles — max % of slots (all early-access roles share this)\n"
               "• Early-access roles — max squads per role (each role's total)\n"
               "• Regular roles — max squads per user (limit per person)\n"
               "Leave any on “No limit” or skip for no restriction."),
    },
    "wizard.cap_early_pct_title": {
        "de": "Vorab-Zugang-Rollen — max. % der Slots",
        "en": "Early-access roles — max % of slots",
    },
    "wizard.cap_regular_squads_title": {
        "de": "Reguläre Rollen — max. Squads pro Nutzer",
        "en": "Regular roles — max squads per user",
    },
    "wizard.cap_early_squads_title": {
        "de": "Vorab-Zugang-Rollen — max. Squads pro Rolle",
        "en": "Early-access roles — max squads per role",
    },
    "wizard.player_roles_step_title": {
        "de": "Rollen-Auswahl",
        "en": "Role selection",
    },
    "wizard.player_roles_step_desc": {
        "de": "Sollen Spieler bei der Anmeldung optional eine Rolle im Squad (z.B. Squad Leader, Medic, Pilot) wählen können?",
        "en": "Should players be able to optionally pick an in-squad role (e.g. Squad Leader, Medic, Pilot) when registering?",
    },
    "edit.property.early_pct_cap": {
        "de": "19. Slot-Limit: Vorab-Zugang (%)",
        "en": "19. Slot limit: early access (%)",
    },
    "edit.property.early_squad_cap": {
        "de": "20. Max. Squads pro Vorab-Zugang-Rolle",
        "en": "20. Max squads per early-access role",
    },
    "gate.seat_cap_reached": {
        "de": "Slot-Kontingent deiner Anmeldegruppe: {usage} — würde das Limit überschreiten.",
        "en": "Your registration group's slot quota: {usage} — would exceed the cap.",
    },
    "gate.squad_role_cap_reached": {
        "de": "Squad-Limit deiner Vorab-Zugang-Rolle: {usage} — würde das Limit überschreiten.",
        "en": "Your early-access role's squad limit: {usage} — would exceed the cap.",
    },

    "log.event_edited": {
        "de": "Event bearbeitet: {user} hat '{property}' geändert (Event: {name})",
        "en": "Event edited: {user} changed '{property}' (Event: {name})",
    },
    "log.recurrence_spawned": {
        "de": "Wiederholung: '{name}' wurde automatisch für {date} {time} angelegt.",
        "en": "Recurrence: '{name}' was auto-scheduled for {date} {time}.",
    },

    # ── Wizard / creation flow ────────────────────────────────────────────
    "wizard.server_capacity": {
        "de": "Server-Kapazität (Spieler)",
        "en": "Server capacity (players)",
    },
    "wizard.squad_sizes": {
        "de": "Squad-Größen (Inf./Fahr./Heli)",
        "en": "Squad sizes (Inf./Veh./Heli)",
    },
    "wizard.max_special_squads": {
        "de": "Max. Fahrzeug-Squads / Max. Heli-Squads",
        "en": "Max vehicle squads / Max heli squads",
    },
    "wizard.max_casters": {
        "de": "Max. Caster-Plätze",
        "en": "Max caster slots",
    },
    "wizard.reg_start": {
        "de": "Registrierungsstart",
        "en": "Registration start",
    },
    "wizard.reg_start_hint": {
        "de": "Leer = 15. des Monats 15:55, oder 'sofort'",
        "en": "Empty = 15th of month 15:55, or 'now'",
    },
    "wizard.immediately": {
        "de": "sofort",
        "en": "now",
    },
    "wizard.reminder_title": {
        "de": "Event-Erinnerung (optional)",
        "en": "Event reminder (optional)",
    },
    "wizard.reminder_none": {
        "de": "Keine Erinnerung",
        "en": "No reminder",
    },
    "wizard.reminder_minutes": {
        "de": "{min} Minuten vorher",
        "en": "{min} minutes before",
    },
    "wizard.squad_rep_title": {
        "de": "Rollen mit Anmeldeberechtigung (optional)",
        "en": "Roles allowed to register (optional)",
    },
    "wizard.squad_rep_desc": {
        "de": "Wähle die Rolle, die Squads anmelden darf:",
        "en": "Select the role that may register squads:",
    },
    "wizard.community_rep_title": {
        "de": "Rollen mit Vorab-Zugang (optional)",
        "en": "Roles with early access (optional)",
    },
    "wizard.caster_role_title": {
        "de": "Caster-Rollen (optional)",
        "en": "Caster roles (optional)",
    },
    "wizard.caster_early_title": {
        "de": "Caster Vorab-Zugang (optional)",
        "en": "Caster early access (optional)",
    },
    "wizard.confirmation_title": {
        "de": "Event-Zusammenfassung — Bitte bestätigen:",
        "en": "Event summary — Please confirm:",
    },
    "wizard.creating": {
        "de": "Event wird erstellt...",
        "en": "Creating event...",
    },
    "wizard.event_cancelled": {
        "de": "Event-Erstellung abgebrochen.",
        "en": "Event creation cancelled.",
    },
    "wizard.summary_name": {
        "de": "Event-Name",
        "en": "Event name",
    },
    "wizard.summary_datetime": {
        "de": "Datum & Uhrzeit",
        "en": "Date & time",
    },
    "wizard.summary_description": {
        "de": "Beschreibung",
        "en": "Description",
    },
    "wizard.summary_registration": {
        "de": "Registrierung",
        "en": "Registration",
    },
    "wizard.summary_reg_immediate": {
        "de": "Sofort geöffnet",
        "en": "Opens immediately",
    },
    "wizard.summary_reg_at": {
        "de": "Öffnet <t:{ts}:f>",
        "en": "Opens <t:{ts}:f>",
    },
    "wizard.summary_roles": {
        "de": "Rollen-Konfiguration",
        "en": "Role configuration",
    },
    "wizard.summary_squad_roles": {
        "de": "Rollen mit Anmeldeberechtigung",
        "en": "Roles allowed to register",
    },
    "wizard.summary_community_roles": {
        "de": "Rollen mit Vorab-Zugang",
        "en": "Roles with early access",
    },
    "wizard.summary_caster_roles": {
        "de": "Caster-Rollen/Benutzer",
        "en": "Caster roles/users",
    },
    "wizard.summary_caster_early": {
        "de": "Caster Vorab-Zugang",
        "en": "Caster early access",
    },
    "wizard.summary_server": {
        "de": "Server-Einstellungen",
        "en": "Server settings",
    },
    "wizard.summary_none": {
        "de": "Keine",
        "en": "None",
    },
    "wizard.summary_recurrence": {
        "de": "Wiederholung",
        "en": "Recurrence",
    },
    "wizard.summary_duration": {
        "de": "Eventdauer",
        "en": "Duration",
    },
    "wizard.summary_spawn_offset": {
        "de": "Folge-Event erstellen nach",
        "en": "Recreate next event after",
    },
    "wizard.summary_slot_limits": {
        "de": "Slot-Limits",
        "en": "Slot limits",
    },
    "wizard.summary_early_pct_cap": {
        "de": "Vorab-Zugang (% der Slots)",
        "en": "Early access (% of slots)",
    },
    "wizard.summary_early_squad_cap": {
        "de": "Max. Squads pro Vorab-Zugang-Rolle",
        "en": "Max squads per early-access role",
    },
    "wizard.reminder_title": {
        "de": "Event-Erinnerung",
        "en": "Event Reminder",
    },
    "wizard.reminder_desc": {
        "de": "Wähle optional eine Erinnerung, die vor dem Event-Start gesendet wird.",
        "en": "Optionally select a reminder to be sent before the event starts.",
    },
    "wizard.reminder_placeholder": {
        "de": "Erinnerung vor Event-Start...",
        "en": "Reminder before event start...",
    },
    "wizard.reminder_none": {
        "de": "Keine Erinnerung",
        "en": "No reminder",
    },
    "wizard.reminder_15": {
        "de": "15 Minuten vorher",
        "en": "15 minutes before",
    },
    "wizard.reminder_30": {
        "de": "30 Minuten vorher",
        "en": "30 minutes before",
    },
    "wizard.reminder_60": {
        "de": "1 Stunde vorher",
        "en": "1 hour before",
    },
    "wizard.reminder_120": {
        "de": "2 Stunden vorher",
        "en": "2 hours before",
    },
    "wizard.reminder_240": {
        "de": "4 Stunden vorher",
        "en": "4 hours before",
    },
    "wizard.reminder_480": {
        "de": "8 Stunden vorher",
        "en": "8 hours before",
    },
    "wizard.reminder_1440": {
        "de": "1 Tag vorher",
        "en": "1 day before",
    },
    "wizard.summary_reminder": {
        "de": "Erinnerung",
        "en": "Reminder",
    },
    "wizard.timing_title": {
        "de": "Erinnerung & Countdown",
        "en": "Reminder & Countdown",
    },
    "wizard.timing_desc": {
        "de": "Optional: eine Erinnerung vor dem Event-Start und ein Countdown vor dem Anmeldestart. Wähle unten oder überspringe.",
        "en": "Optional: a reminder before the event starts, and a countdown before registration opens. Pick below or skip.",
    },
    "wizard.countdown_placeholder": {
        "de": "Countdown vor Anmeldestart...",
        "en": "Countdown before registration opens...",
    },
    "wizard.countdown_none": {
        "de": "Kein Countdown",
        "en": "No countdown",
    },
    "wizard.countdown_10s": {
        "de": "10 Sekunden vorher",
        "en": "10 seconds before",
    },
    "wizard.countdown_60s": {
        "de": "1 Minute vorher",
        "en": "1 minute before",
    },
    "wizard.countdown_300s": {
        "de": "5 Minuten vorher",
        "en": "5 minutes before",
    },
    "wizard.countdown_600s": {
        "de": "10 Minuten vorher",
        "en": "10 minutes before",
    },
    "wizard.countdown_900s": {
        "de": "15 Minuten vorher",
        "en": "15 minutes before",
    },
    "wizard.countdown_1800s": {
        "de": "30 Minuten vorher",
        "en": "30 minutes before",
    },
    "wizard.countdown_3600s": {
        "de": "1 Stunde vorher",
        "en": "1 hour before",
    },
    "wizard.countdown_7200s": {
        "de": "2 Stunden vorher",
        "en": "2 hours before",
    },
    "wizard.countdown_14400s": {
        "de": "4 Stunden vorher",
        "en": "4 hours before",
    },
    "wizard.countdown_28800s": {
        "de": "8 Stunden vorher",
        "en": "8 hours before",
    },
    "wizard.summary_countdown": {
        "de": "Countdown",
        "en": "Countdown",
    },
    "wizard.caster_stream_select_title": {
        "de": "Dürfen Caster einen Stream-Link angeben?",
        "en": "May casters provide a stream link?",
    },
    "wizard.caster_stream_yes": {
        "de": "Ja — Stream-Link bei der Anmeldung erlauben",
        "en": "Yes — allow a stream link at registration",
    },
    "wizard.caster_stream_no": {
        "de": "Nein — keine Stream-Links",
        "en": "No — no stream links",
    },
    "wizard.summary_caster_stream": {
        "de": "Caster-Stream-Links",
        "en": "Caster stream links",
    },
    "wizard.summary_caster_stream_yes": {
        "de": "Aktiviert",
        "en": "Enabled",
    },
    "wizard.summary_caster_stream_no": {
        "de": "Deaktiviert",
        "en": "Disabled",
    },
    "wizard.ping_select_title": {
        "de": "Ausgewählte Rollen/Benutzer bei Anmeldestart benachrichtigen?",
        "en": "Notify the selected roles/users when registration opens?",
    },
    "wizard.ping_yes": {
        "de": "Ja — bei Anmeldestart per @-Erwähnung pingen",
        "en": "Yes — @mention them when registration opens",
    },
    "wizard.ping_no": {
        "de": "Nein — ohne Benachrichtigung öffnen",
        "en": "No — open silently, no notification",
    },
    "wizard.summary_ping": {
        "de": "Ping bei Öffnung",
        "en": "Ping on open",
    },
    "wizard.summary_ping_yes": {
        "de": "Ja",
        "en": "Yes",
    },
    "wizard.summary_ping_no": {
        "de": "Nein",
        "en": "No",
    },
    "wizard.squad_limit_title": {
        "de": "Squad-Limit & Optionen (optional)",
        "en": "Squad Limit & Options (optional)",
    },
    "wizard.squad_limit_desc": {
        "de": "Wie viele Squads darf ein Spieler maximal anmelden (Standard: {default})?",
        "en": "How many squads can a user register at most (default: {default})?",
    },
    "wizard.squad_limit_placeholder": {
        "de": "Max. Squads pro Spieler",
        "en": "Max squads per user",
    },
    "wizard.player_roles_select_placeholder": {
        "de": "Rollenauswahl bei Anmeldung...",
        "en": "Role selection at registration...",
    },
    "wizard.player_roles_enabled": {
        "de": "Rollenauswahl aktivieren",
        "en": "Enable role selection",
    },
    "wizard.player_roles_disabled": {
        "de": "Rollenauswahl deaktivieren",
        "en": "Disable role selection",
    },
    "wizard.summary_player_roles": {
        "de": "Rollenauswahl",
        "en": "Role selection",
    },
    "wizard.summary_player_roles_yes": {
        "de": "Aktiviert",
        "en": "Enabled",
    },
    "wizard.summary_player_roles_no": {
        "de": "Deaktiviert",
        "en": "Disabled",
    },
    "wizard.dont_waste_step_title": {
        "de": "Slots nicht verschwenden",
        "en": "Don't waste slots",
    },
    "wizard.dont_waste_step_desc": {
        "de": ("Die Anzahl der Infanterie-Squads ist immer gerade (gleich viele pro Team), "
               "dadurch bleiben **{unused}** Plätze ungenutzt. Wenn aktiviert, können diese "
               "Plätze durch größere Squads genutzt werden — immer in gleicher Anzahl pro "
               "Größe, damit beide Teams gespiegelt werden können. Angeboten werden die "
               "Größen, die die freien Plätze mit möglichst wenigen übergroßen Squads "
               "ausnutzen."),
        "en": ("The infantry squad count is always even (same number per team), which "
               "leaves **{unused}** seats unused. When enabled, those seats can be used by "
               "bigger squads — always in equal numbers per size so both teams can be "
               "mirrored. Offered are the sizes that use the free seats with as few "
               "oversized squads as possible."),
    },
    "wizard.dont_waste_select_placeholder": {
        "de": "Ungenutzte Plätze verwenden...",
        "en": "Use leftover slots...",
    },
    "wizard.dont_waste_sizes_placeholder": {
        "de": "Erlaubte Übergrößen wählen (Standard: alle)...",
        "en": "Pick allowed oversized sizes (default: all)...",
    },
    "wizard.dont_waste_size_option": {
        "de": "{size} Spieler",
        "en": "{size} players",
    },
    "wizard.dont_waste_max_placeholder": {
        "de": "Max. Anzahl übergroßer Squads (Standard: unbegrenzt)...",
        "en": "Max. number of oversized squads (default: unlimited)...",
    },
    "wizard.dont_waste_max_unlimited": {
        "de": "Unbegrenzt",
        "en": "Unlimited",
    },
    "wizard.dont_waste_max_option": {
        "de": "{n} übergroße Squads ({per_team} pro Team)",
        "en": "{n} oversized squads ({per_team} per team)",
    },
    "wizard.dont_waste_enabled": {
        "de": "Slots nicht verschwenden aktivieren",
        "en": "Enable don't waste slots",
    },
    "wizard.dont_waste_disabled": {
        "de": "Slots nicht verschwenden deaktivieren",
        "en": "Disable don't waste slots",
    },
    "wizard.summary_dont_waste": {
        "de": "Slots nicht verschwenden",
        "en": "Don't waste slots",
    },
    "wizard.summary_dont_waste_yes": {
        "de": "Aktiviert",
        "en": "Enabled",
    },
    "wizard.summary_dont_waste_no": {
        "de": "Deaktiviert",
        "en": "Disabled",
    },
    "ping.reg_closed": {
        "de": "**Die Registrierung für {name} ist geschlossen.**",
        "en": "**Registration for {name} is closed.**",
    },

    # ── Export ────────────────────────────────────────────────────────────
    "export.csv_header": {
        "de": "Hier ist die exportierte Squad-Liste für {name}:",
        "en": "Here is the exported squad list for {name}:",
    },

    # ── Messages clear ────────────────────────────────────────────────────
    "clear.confirm_title": {
        "de": "Nachrichten löschen?",
        "en": "Delete messages?",
    },
    "clear.confirm_desc": {
        "de": "**{count} Nachrichten** löschen?{reason}\n\nNicht rückgängig machbar!",
        "en": "Delete **{count} messages**?{reason}\n\nThis cannot be undone!",
    },
    "clear.confirm_button": {
        "de": "Ja, löschen",
        "en": "Yes, delete",
    },
    "clear.deleted": {
        "de": "{count} Nachrichten gelöscht.",
        "en": "{count} messages deleted.",
    },
    "clear.range_error": {
        "de": "Anzahl muss zwischen 1 und 100 liegen.",
        "en": "Count must be between 1 and 100.",
    },

    # ── Help ──────────────────────────────────────────────────────────────
    "help.title": {
        "de": "Event-Bot Hilfe",
        "en": "Event Bot Help",
    },
    "help.admin_title": {
        "de": "Admin-Befehle für Event-Management",
        "en": "Admin commands for event management",
    },

    # ── Settings field labels (used in wizard summary + other views) ─────
    "settings.server_max_players": {
        "de": "Server-Kapazität",
        "en": "Server capacity",
    },
    "settings.infantry_squad_size": {
        "de": "Infanterie-Squadgröße",
        "en": "Infantry squad size",
    },
    "settings.vehicle_squad_size": {
        "de": "Fahrzeug-Squadgröße",
        "en": "Vehicle squad size",
    },
    "settings.heli_squad_size": {
        "de": "Heli-Squadgröße",
        "en": "Heli squad size",
    },
    "settings.max_vehicle_squads": {
        "de": "Max. Fahrzeug-Squads",
        "en": "Max vehicle squads",
    },
    "settings.max_heli_squads": {
        "de": "Max. Heli-Squads",
        "en": "Max heli squads",
    },
    "settings.max_caster_slots": {
        "de": "Max. Caster-Plätze",
        "en": "Max caster slots",
    },
    "settings.max_squads_per_user": {
        "de": "Max. Squads pro Spieler",
        "en": "Max squads per user",
    },

    # ── Config Defaults editor ────────────────────────────────────────────
    "config_defaults.title": {
        "de": "Standard-Event-Einstellungen bearbeiten",
        "en": "Edit default event settings",
    },
    "config_defaults.intro": {
        "de": "Wähle eine Eigenschaft aus dem Dropdown, um sie zu ändern.",
        "en": "Choose a property from the dropdown below to change it.",
    },
    "config_defaults.footer": {
        "de": "Eigenschaft wählen · „Fertig“ zum Beenden",
        "en": "Pick a property · “Done” to finish",
    },
    "config_defaults.finished": {
        "de": "Standard-Einstellungen gespeichert.",
        "en": "Default settings saved.",
    },
    "config_defaults.channel_link": {
        "de": "Zurück zum Kanal",
        "en": "Back to channel",
    },
    "config_defaults.log_changed": {
        "de": "Standard-Einstellung geändert: {user} hat '{property}' auf '{value}' gesetzt.",
        "en": "Default setting changed: {user} set '{property}' to '{value}'.",
    },
    "config_defaults.prop.server_max_players": {
        "de": "1. Server-Kapazität (Spieler)",
        "en": "1. Server capacity (players)",
    },
    "config_defaults.prop.max_caster_slots": {
        "de": "2. Max. Caster-Plätze",
        "en": "2. Max caster slots",
    },
    "config_defaults.prop.max_vehicle_squads": {
        "de": "3. Max. Fahrzeug-Squads",
        "en": "3. Max vehicle squads",
    },
    "config_defaults.prop.max_heli_squads": {
        "de": "4. Max. Heli-Squads",
        "en": "4. Max heli squads",
    },
    "config_defaults.prop.infantry_squad_size": {
        "de": "5. Infanterie-Squadgröße",
        "en": "5. Infantry squad size",
    },
    "config_defaults.prop.vehicle_squad_size": {
        "de": "6. Fahrzeug-Squadgröße",
        "en": "6. Vehicle squad size",
    },
    "config_defaults.prop.heli_squad_size": {
        "de": "7. Heli-Squadgröße",
        "en": "7. Heli squad size",
    },
    "config_defaults.prop.max_squads_per_user": {
        "de": "8. Max. Squads pro Spieler",
        "en": "8. Max squads per user",
    },
    "config_defaults.prop.caster_registration_enabled": {
        "de": "9. Caster-Registrierung",
        "en": "9. Caster registration",
    },
    "config_defaults.prop.registration_countdown_seconds": {
        "de": "10. Countdown-Sekunden",
        "en": "10. Countdown seconds",
    },

    # ── Reminder ─────────────────────────────────────────────────────────
    "reminder.set": {
        "de": "Erinnerung auf **{minutes} Minuten** vor Event-Start gesetzt.",
        "en": "Reminder set to **{minutes} minutes** before event start.",
    },
    "reminder.disabled": {
        "de": "Event-Erinnerung deaktiviert.",
        "en": "Event reminder disabled.",
    },
    "reminder.event_starting_soon": {
        "de": "**{name}** startet <t:{ts}:R>!\nEvent-Start: <t:{ts}:f>",
        "en": "**{name}** starts <t:{ts}:R>!\nEvent start: <t:{ts}:f>",
    },
    "reminder.thread_name": {
        "de": "Erinnerung – {name}",
        "en": "Reminder – {name}",
    },
    "log.reminder_set": {
        "de": "Erinnerung gesetzt: {user} hat {minutes} Min. vor Event-Start gesetzt",
        "en": "Reminder set: {user} set {minutes} min before event start",
    },

    # ── Role management ──────────────────────────────────────────────────
    "roles.updated": {
        "de": "Event-Rollen aktualisiert:",
        "en": "Event roles updated:",
    },
    "roles.no_changes": {
        "de": "Keine Änderungen — die ausgewählten Rollen sind bereits gesetzt.",
        "en": "No changes — the selected roles are already set.",
    },
    "roles.cleared": {
        "de": "Event-Rollen gelöscht: {role_type}",
        "en": "Event roles cleared: {role_type}",
    },
    "roles.cleared_all": {
        "de": "Alle Event-Rollen gelöscht.",
        "en": "All event roles cleared.",
    },
    "roles.no_roles": {
        "de": "Keine Rollen zum Löschen vorhanden.",
        "en": "No roles to clear.",
    },
    "log.roles_updated": {
        "de": "Event-Rollen aktualisiert von {user}: {changes}",
        "en": "Event roles updated by {user}: {changes}",
    },
    "log.roles_cleared": {
        "de": "Event-Rollen gelöscht von {user}: {role_type}",
        "en": "Event roles cleared by {user}: {role_type}",
    },

    # ── Admin squad management ───────────────────────────────────────────
    "admin.squad_added": {
        "de": "Squad **{name}** ({type}, {size} Spieler) hinzugefügt. Status: {status}",
        "en": "Squad **{name}** ({type}, {size} players) added. Status: {status}",
    },
    "admin.squad_added_waitlist": {
        "de": "Warteliste (Position {pos})",
        "en": "Waitlist (position {pos})",
    },
    "admin.squad_added_registered": {
        "de": "Angemeldet",
        "en": "Registered",
    },
    "admin.squad_type_full_waitlist": {
        "de": "Warteliste ({type}-Plätze voll)",
        "en": "Waitlist ({type} slots full)",
    },
    "admin.squad_edited": {
        "de": "Squad **{name}** Größe geändert: {old} → {new}",
        "en": "Squad **{name}** size changed: {old} → {new}",
    },
    "admin.confirm_remove_squad": {
        "de": "Squad **{name}** wirklich entfernen?",
        "en": "Remove squad **{name}**?",
    },
    "admin.confirm_remove_caster": {
        "de": "Caster **{name}** wirklich entfernen?",
        "en": "Remove caster **{name}**?",
    },
    "admin.squad_removed": {
        "de": "Squad **{name}** wurde entfernt ({freed} Slots freigegeben).",
        "en": "Squad **{name}** has been removed ({freed} slots freed).",
    },
    "admin.squad_not_found": {
        "de": "Squad '{name}' nicht gefunden (weder angemeldet noch auf der Warteliste).",
        "en": "Squad '{name}' not found (not registered or waitlisted).",
    },
    "admin.waitlist_title": {
        "de": "Warteliste — {name}",
        "en": "Waitlist — {name}",
    },
    "admin.waitlist_empty": {
        "de": "Die Warteliste ist leer.",
        "en": "The waitlist is empty.",
    },
    "admin.waitlist_squad_entry": {
        "de": "**{pos}.** {name} ({type}, {size} Spieler)",
        "en": "**{pos}.** {name} ({type}, {size} players)",
    },
    "admin.waitlist_caster_entry": {
        "de": "**{pos}.** {name} (<@{uid}>)",
        "en": "**{pos}.** {name} (<@{uid}>)",
    },
    "admin.assignments_title": {
        "de": "Benutzer-Zuweisungen",
        "en": "User Assignments",
    },
    "admin.assignments_empty": {
        "de": "Keine Zuweisungen vorhanden.",
        "en": "No assignments found.",
    },
    "admin.assignment_reset": {
        "de": "Zuweisung von {user} wurde zurückgesetzt (war: {squads}).",
        "en": "Assignment for {user} has been reset (was: {squads}).",
    },
    "admin.user_not_assigned": {
        "de": "Dieser Benutzer hat keine aktive Zuweisung.",
        "en": "This user has no active assignment.",
    },
    "admin.invalid_size": {
        "de": "Ungültige Größe. Muss mindestens 1 sein.",
        "en": "Invalid size. Must be at least 1.",
    },
    "log.admin_squad_added": {
        "de": "Admin: {user} hat Squad '{squad}' ({type}, {size}) hinzugefügt",
        "en": "Admin: {user} added squad '{squad}' ({type}, {size})",
    },
    "log.admin_squad_edited": {
        "de": "Admin: {user} hat Squad '{squad}' Größe {old}→{new} geändert",
        "en": "Admin: {user} changed squad '{squad}' size {old}→{new}",
    },
    "log.admin_squad_removed": {
        "de": "Admin: {user} hat Squad '{squad}' entfernt",
        "en": "Admin: {user} removed squad '{squad}'",
    },
    "log.admin_assignment_reset": {
        "de": "Admin: {user} hat Zuweisung von {target} zurückgesetzt",
        "en": "Admin: {user} reset assignment for {target}",
    },

    # ── Role gating ──────────────────────────────────────────────────────
    "gate.squad_denied": {
        "de": "Du hast nicht die erforderliche Rolle oder Berechtigung, um dich anzumelden.",
        "en": "You do not have the required role or permission to register.",
    },
    "gate.caster_denied": {
        "de": "Du hast nicht die erforderliche Rolle oder Berechtigung, um dich als Caster anzumelden.",
        "en": "You do not have the required role or permission to register as a caster.",
    },

    # ── Post-creation wizard ─────────────────────────────────────────────
    "wizard.squad_roles_title": {
        "de": "Rollen-Konfiguration: Anmeldeberechtigung",
        "en": "Role Configuration: Registration Access",
    },
    "wizard.squad_roles_desc": {
        "de": "Wähle optional, wer sich anmelden darf und wer Vorab-Zugang vor der Öffnung erhält.\nÜberspringe diesen Schritt, wenn jeder sich anmelden darf.",
        "en": "Optionally choose who may register, and who gets early access before registration opens.\nSkip this step if anyone may register.",
    },
    "wizard.caster_roles_title": {
        "de": "Rollen-Konfiguration: Caster-Rollen",
        "en": "Role Configuration: Caster Roles",
    },
    "wizard.caster_roles_desc": {
        "de": "Wähle optional Rollen/Benutzer, die sich als Caster anmelden dürfen und Vorab-Zugang erhalten.\nÜberspringe diesen Schritt, wenn jeder sich als Caster anmelden darf.",
        "en": "Optionally select roles/users who can register as casters and get early access.\nSkip this step if anyone should be allowed to register as a caster.",
    },
    "wizard.continue": {
        "de": "Weiter →",
        "en": "Continue →",
    },
    "wizard.complete": {
        "de": "Rollen-Konfiguration abgeschlossen!",
        "en": "Role configuration complete!",
    },

    # ── Admin caster ─────────────────────────────────────────────────────
    "admin.caster_added": {
        "de": "**{user}** wurde als Caster hinzugefügt.",
        "en": "**{user}** has been added as a caster.",
    },
    "admin.caster_added_waitlist": {
        "de": "Alle Caster-Plätze sind belegt. **{user}** wurde auf die Caster-Warteliste gesetzt (Position {pos}).",
        "en": "All caster slots are full. **{user}** has been added to the caster waitlist (position {pos}).",
    },
    "admin.caster_already_registered": {
        "de": "**{user}** ist bereits als Caster angemeldet.",
        "en": "**{user}** is already registered as a caster.",
    },
    "log.admin_caster_added": {
        "de": "Admin: {admin} hat {user} als Caster hinzugefügt",
        "en": "Admin: {admin} added {user} as caster",
    },
    "admin.select_caster_add": {
        "de": "Wähle den Benutzer, der als Caster hinzugefügt werden soll:",
        "en": "Select the user to add as caster:",
    },
    "admin.caster_removed": {
        "de": "**{name}** wurde als Caster entfernt.",
        "en": "**{name}** has been removed as caster.",
    },
    "admin.caster_not_found": {
        "de": "Dieser Caster wurde nicht gefunden (möglicherweise bereits entfernt).",
        "en": "This caster was not found (may have already been removed).",
    },
    "log.admin_caster_removed": {
        "de": "Admin: {admin} hat Caster {name} entfernt",
        "en": "Admin: {admin} removed caster {name}",
    },
}


def t(key: str, lang: Optional[str] = None, **kwargs) -> str:
    """Get a translated string.

    Parameters
    ----------
    key : str
        Dotted key into the translation table, e.g. ``"squad.registered"``.
    lang : str | None
        Two-letter language code (``"de"`` or ``"en"``).  Falls back to
        ``DEFAULT_LANGUAGE`` if *None* or unsupported.
    **kwargs
        Format variables substituted into the string via :meth:`str.format`.
    """
    if lang not in SUPPORTED_LANGUAGES:
        lang = DEFAULT_LANGUAGE

    entry = _STRINGS.get(key)
    if entry is None:
        return f"[missing: {key}]"

    text = entry.get(lang)
    if text is None:
        text = entry.get(DEFAULT_LANGUAGE, f"[missing: {key}/{lang}]")

    if kwargs:
        try:
            text = text.format(**kwargs)
        except (KeyError, IndexError):
            pass  # Return unformatted rather than crash

    return text


def get_language_name(code: str) -> str:
    """Return human-readable language name."""
    return {"de": "Deutsch", "en": "English"}.get(code, code)
