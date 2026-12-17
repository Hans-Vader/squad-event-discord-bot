# Squad-Event-Registration Discord Bot

A Discord bot for managing squad-based events with interactive registration, waitlist management, and automatic server slot calculation.

![Discord Bot](https://img.shields.io/badge/Discord-Bot-7289DA?style=for-the-badge&logo=discord)
![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Discord.py](https://img.shields.io/badge/Discord.py-2.0+-7289DA?style=for-the-badge&logo=discord&logoColor=white)

## Features

- **Two event modes** — **Representative mode** (register a squad with a name and a lead) or **Player mode** (register yourself individually with an optional in-squad role; the bot auto-forms squads from arrival order, no casters, one-user-one-registration). Picked at creation: `/create_event` shows both modes side by side and you choose one with a button.
- **Tentative ("maybe") sign-ups (player mode)** — players can sign up as tentative with the **Tentative** (🤔) button: they pick a squad type (+ optional role) but take no real seat and are listed separately at the bottom of the embed, one field per squad type. Mutually exclusive with a firm sign-up (switching either way carries the type+role over, freeing/promoting seats as needed). Organizers can nudge tentatives to commit via the **Ask tentatives** (📨) button in the admin panel — picking specific tentatives (or all), then pinging them in a public or private thread, or DMing each one. A sibling **Ask registered** (📨) button does the same for the firmly-registered players — a reminder asking them to confirm attendance or withdraw via **Decline** (both modes).
- **Decline / "not attending" toggle (player mode)** — the **Decline** (❌) button doubles as a not-attending toggle: a player with no seat/waitlist/tentative spot who clicks it is marked **declined** and listed in a **🚫 Abgemeldet** field as the very last section of the embed (click again to withdraw — no confirmation, nothing is removed). Registering or going tentative clears the mark automatically.
- **Guided squad registration** — Step-by-step flow with a dropdown for squad type (Infantry/Vehicle/Heli) in rep mode; type + optional multi-role picker (Squad Leader, Medic, Pilot, …) in player mode. The role picker is itself toggleable by the event creator — disable it and players pick no role and no roles show in the embed. Squad Leaders sort to the top of their squad and are routed into squads without an existing SL when capacity allows.
- **Three squad types** — Infantry, Vehicle, and Heli squads with independent size and count limits
- **Server slot calculation** — Organizers enter the number of infantry squads; player seats = Σ squad count × squad size over all squad types, and the server size is that plus casters. In rep mode the infantry squad count must be even so both teams get the same count; player mode takes any count. Existing events and guild defaults are converted automatically
- **Large squads** — Besides the normal infantry squad size, organizers can add extra infantry squad types with their own size (above normal, up to 9) and their own count (even in rep mode), e.g. `7:2, 9:2`. Set in the wizard (**Large squads** step) or via the DM editor (**Large squads**). In rep mode the squad-type dropdown lists each large size with its remaining count; a full size sends the squad to the waitlist (with its size), where it waits until that size has room. In player mode new squads are opened normal size first, then the large sizes ascending
- **Multi-squad support** — Configurable number of squads per player (1–20)
- **Caster + squad simultaneously** — Players can register as caster AND with squads
- **Caster stream links** — Optional per-event: casters may add a link to their stream when registering (organizers adding a caster via the admin panel get the same field for them), shown as a clickable **🔴 Stream** link behind their name in the event embed. Pressing the caster button again reopens the field to change or clear the link. Toggled by the organizer during creation and later via the DM editor (**Caster stream links**); off by default. Links are validated (http/https only, no whitespace or brackets) so they can't break the embed markup
- **Role-based access control** — Squad-Rep, Community-Rep, and Caster roles/users restrict who can register (multi-select with roles and individual users)
- **Early access** — Community-Rep and Caster early-access roles/users can register before the event opens
- **Automatic waitlist** — Squads and casters are promoted automatically when slots open up (with DM notification)
- **Registration countdown** — Configurable countdown message before registration opens (auto-deleted when registration starts)
- **Event reminders** — Configurable reminder notification X minutes before event start
- **Event image** — Optional embed image configurable via DM (upload or URL)
- **Calendar export** — Any user can click the **Calendar** button on the event embed to download a `.ics` file for import into Google Calendar, Outlook, Apple Calendar, etc.
- **DM-based event editing** — Organizers edit event properties in a guided DM conversation (18 editable properties)
- **Recurring events** — 12 recurrence types (intervals, weekday-of-month, specific date, specific weekdays/month-days). When the cycle fires, the old event is archived (summary logged + embed deleted) and a fresh event is posted automatically with the same config
- **Configurable event duration** — Set event length (30min–24h presets). Event is archived at `start + duration`; recurrence anchors on this
- **Configurable spawn delay** — For recurring events, the delay between the current event's end and the follow-up's creation (1min–1week presets, default 5min). During this window the old embed stays visible as a read-only snapshot
- **Registration auto-closes at event start** — New signups, unregistrations, and squad swaps are rejected once the event begins
- **Admin panel** — Buttons to add/remove squads and casters (rep mode) or multi-select add/remove players including waitlisted entries (player mode), edit and delete events
- **Interactive UI** — Buttons, dropdowns, modals, and user selectors directly in Discord
- **Per-guild configuration** — All settings stored per server in SQLite, managed via slash commands
- **Multi-language** — German and English, configurable per server
- **Concurrency-safe** — `asyncio.Lock` prevents race conditions during simultaneous registrations
- **Atomic data persistence** — SQLite database with JSON blobs for event data
- **Debounced display updates** — Event display updates are batched during mass registrations

## Commands

### User Commands

| Command | Description |
|---|---|
| `/help` | Show available commands |

### Interactive Buttons (in the Event Embed)

All buttons are visible to every user. Permissions are checked on click.

- **Squad** (🪖) — Rep mode: starts the guided registration (type → name)
- **Join** (🪖) — Player mode: pick type and optional in-squad role, then auto-assigned to a squad
- **Tentative** (🤔) — Player mode: sign up as "maybe" (pick type + optional role) without taking a squad seat; switch to/from a firm sign-up at any time
- **Caster** (🎙️) — Direct caster registration; with caster stream links enabled it opens a modal with an optional stream-link field (and reopens it later to edit the link)
- **Decline** (❌) — Unregister squad/caster/tentative with confirmation. Player-mode second action: clicking while not registered toggles a **declined** ("not attending") mark, shown as the last embed section
- **Admin** (⚙️) — Opens admin panel (organizer only)
- **Calendar** (📅) — Download an `.ics` file to import the event into any calendar app

### Admin Panel (Organizer role required)

The admin panel opens via the **Admin** button and provides actions grouped per row:

| Row | Buttons |
|---|---|
| Squad | Add Squad (with type and representative user selection) · Remove Squad |
| Caster | Add Caster (user selector) · Remove Caster |
| Player (player mode) | Add Player · Remove Player · **Ask tentatives** (📨) — first pick which tentatives to ask (multi-select) or "Ask all", then ask them whether they'll join via a public/private thread ping or DM |
| Registration | Open Registration · Close Registration (· Consolidate Squads · Edit Squads in player mode) · **Ask registered** (📨) — remind firmly-registered players to confirm/withdraw, same picker + thread/DM delivery as *Ask tentatives* (both modes) |
| Event | Edit Event (via DM) · Delete Event |

### Organizer Commands

| Command | Description |
|---|---|
| `/create_event` | Create a new event (guided wizard) — a channel can hold several active events at once |
| `/update` | Refresh event display |
| `/set_event_roles` | Add roles to the event (ping, squad-rep, community-rep, caster, caster early-access) |
| `/clear_event_roles` | Clear event roles (all or by category) |
| `/admin_edit_squad` | Edit a squad's size (rep mode only) |
| `/admin_waitlist` | Show the current waitlist |
| `/admin_user_assignments` | Show all user-squad assignments |
| `/admin_reset_assignment` | Reset a user's assignment |
| `/export_csv` | Export squad list as CSV |

> **Multiple events per channel:** a channel can hold several active events at the same time — each is its own embed post with its own buttons. To manage a specific event (edit, open/close, delete, …), use the **⚙️ Admin** button on that event's post. When a channel-scoped command (`/update`, `/set_event_roles`, `/admin_waitlist`, `/export_csv`, …) runs in a channel with more than one active event, the bot shows a picker so you choose which event it applies to. There is no separate `/delete_event` command — delete via the **⚙️ Admin** button on the event's post.

### Server Setup Commands (Admin only)

| Command | Description |
|---|---|
| `/setup` | Initial server setup (organizer role, log channel, language) |
| `/set_organizer_role` | Set the organizer role |
| `/set_language` | Set bot language (de/en) |
| `/set_log_channel` | Set the log channel |
| `/config_defaults` | Edit default event parameters via DM dialog (organizer only) |
| `/sync` | Sync slash commands with Discord |

## Event Creation

Event creation uses a multi-step wizard:

**Step 1 — Modal (Basic Info):**
- Event name, date, time, description
- Registration start time (date/time or "sofort"/"now" for immediately)

**Step 2 — Modal (Server Configuration):**
- Infantry squads (count, even), max caster slots (0 = casters disabled), squad sizes (Infantry / Vehicle / Heli, each 1–9), max vehicle squads, max heli squads
- All pre-filled from server defaults (`/config_defaults`)

**Step 3 — Squad Roles:**
- Squad-Rep roles/users — who can register squads (role gate)
- Community-Rep roles/users — who can register before registration opens (early access)
- Ping on open toggle

**Step 4 — Caster Roles:**
- Caster roles/users — who can register as caster (role gate)
- Caster early-access roles/users
- Ping on open toggle
- Caster stream links — whether casters may add a stream link when registering (default: off)

**Step 5 — Timing:**
- Event reminder (0–1440 minutes before event start)
- Registration countdown (0–28800 seconds before registration opens)

**Step 6 — Squad Limit:**
- Max squads per user (1–20) — skipped entirely when a registration-role gate is configured, because the limit is then set in the Slot Limits step

**Step 7 — Large squads (skipped when the infantry squad size is already 9):**
- One dropdown per size (the largest four sizes above the normal size) with an even count each (0–24); Skip means no large squads

**Step 8 — Confirmation:**
- Summary embed with all settings including the computed server capacity — confirm or cancel

Each step can be skipped. Server defaults from `/config_defaults` are used as starting values.

Slot calculation example:
```
Infantry: 14 squads × 6 = 84 seats
Vehicle:   5 squads × 2 = 10 seats
Heli:      2 squads × 1 =  2 seats
Player seats                = 96
Casters                     =  2
Server size                 = 98
```

The infantry squad count must be even so both teams get the same count; an odd entry is rejected. Existing events and server defaults created with the old "server max players" setting are converted automatically on first load.

## DM Event Editing

Organizers can edit a running event via DM by clicking **Edit Event** in the admin panel. The bot sends a grouped property list:

**General:** Name, Date, Time, Duration, Description, Image (shown as a clickable **view** link)
**Squads:** Infantry squads (count), Infantry size, Large squads (`7:2, 9:2` = two squads of 7 and two of 9), Vehicle/heli squads (0 = disabled) and their sizes, Caster slots and Max squads per player (rep mode only)
**Registration:** Registration start, Reminder, Early-access limits (only once early-access roles are set; squads per role in rep mode only), Role selection (player mode), Caster stream links (rep mode with caster slots)
**Recurrence:** Recurrence, Next event after (spawn delay, only on recurring events)

Rows are numbered 1..N in display order; rows that have no effect on the event are hidden, so numbers can differ between events.

Each edit shows old → new value with a confirmation step. The event display updates automatically after each change. Edits to date/time, recurrence, duration, or spawn delay are validated — if the next recurrence would fire during the current event (start → end + spawn delay), the edit is rejected with a specific reason.

### Changing sizes or counts after sign-ups started

Squad sizes and counts (including large squads, and max vehicle/heli squads, which can be set to 0) can be changed while people are signed up. The bot re-fits squads and waitlists:

- **Grow** (more or bigger squads): the waitlist moves up into the new seats.
- **Shrink**: the overflow goes to the **front** of the waitlist. Player mode: the last-joined players of a squad that got smaller, and the highest-numbered squads when the count goes down. Rep mode: the newest teams; a size edit simply resizes the teams.
- **Large size removed**: rep mode: those teams wait until the size exists again. Player mode: the removed squads' players go to the front of the waitlist and move into any free seat.
- Whenever someone would move or a squad would be removed, the editor first shows a **Confirm / Cancel** summary. Nothing is saved until you confirm; the edit is then applied to the current state. Affected people get a DM and one line goes to the log channel.

### Upgrade note

Existing events and server defaults are converted automatically (server size becomes squad counts, "Don't Waste Slots" is gone). Recurring events that had "Don't Waste Slots" on but no squads above the normal size registered lose their large squads; the organizer re-enters them once in the editor (**Large squads**, e.g. `7:2, 9:2`).

## Recurring Events

Events can auto-spawn a follow-up when they end. Configured via the DM editor properties **Recurrence**, **Duration**, and **Next event after** (spawn delay).

- **Non-recurring**: event is archived at `start + duration` (summary logged, embed deleted).
- **Recurring**: embed stays visible as a read-only snapshot until `start + duration + spawn_delay`, then old is archived and new event is posted atomically. Config (name, slot sizes, roles, recurrence, duration, spawn delay) is inherited; runtime state is reset.

See [USER_GUIDE.md](USER_GUIDE.md#recurring-events) for the 12 recurrence types, preset lists, and validation rules.

## Installation

### Prerequisites

- Docker & Docker Compose (recommended)
- Or: Python 3.12+ for local development. The production Docker image runs **Python 3.14** — the supported target, so run the test suite on 3.14 too.
- Discord Bot Token ([Developer Portal](https://discord.com/developers/applications))

### Discord Bot Permissions

#### Privileged Gateway Intents (Developer Portal → Bot)

Both must be enabled manually:

| Intent | Reason |
|---|---|
| **Server Members Intent** | Read member roles to check organizer/squad-rep/caster permissions |
| **Message Content Intent** | Read DM replies during the guided event-edit conversation |

Presence Intent is not required.

#### Bot Permissions (OAuth2 invite)

| Permission | Reason |
|---|---|
| View Channels | Access event channels |
| Send Messages | Post event embeds, responses, and DMs |
| Embed Links | Render event displays as embeds |
| Attach Files | Deliver `/export_csv` output |
| Read Message History | Re-fetch event messages to refresh the display |
| Manage Messages | Edit/delete event, countdown, and ping messages |
| Create Public Threads | Attach the event reminder as a thread on the event message |
| Send Messages in Threads | Post the reminder content inside that thread |
| Mention @everyone, @here and All Roles | Ping configured roles on registration open / event reminder |
| Use Application Commands | Run the slash commands |

Permission integer: `397284488256`. Alternatively, grant **Administrator** for a quick setup.

The bot does **not** need: Manage Roles, Manage Channels, Manage Server, Kick/Ban/Moderate Members, Manage Nicknames, voice permissions, or Add Reactions.

### Role Icons (optional)

Squad roles can display a custom kit icon in the registration dropdown and event embed.
These come from **Application Emojis** on your bot: upload the images once under
**Developer Portal → your application → Emoji**. Application-emoji IDs are global, so a
single set works in every server the bot joins — no per-guild upload, no config to edit.

Name each emoji exactly as listed; the bot resolves them by name on startup. Any emoji
you skip simply falls back to the role's text label (nothing breaks).

| Emoji name | Role(s) |
|---|---|
| `sl` | Squad Leader |
| `medic` | Medic |
| `rm` | Rifleman |
| `lmg` | Automatic Rifleman |
| `hmg` | Machine Gunner |
| `combat` | Combat Engineer |
| `lat` | Light Anti Tank |
| `hat` | Heavy Anti Tank |
| `gran` | Grenadier |
| `marksman` | Marksman |
| `scout` | Scout, Spotter |
| `sniper` | Sniper |
| `logi` | Logi driver |
| `mortar` | Mortar |
| `crewman` | Gunner |
| `vic_sl` | Driver |
| `pilot` | Pilot |
| `unarmed` | shown when the role picker is on but a player chose no role |

On startup the log shows `Application emojis loaded: N`.

### Docker (recommended)

1. Clone the repository:
   ```bash
   git clone https://github.com/Hans-Vader/squad-event-discord-bot.git
   cd squad-event-discord-bot
   ```

2. Create `.env` (based on `.env.dist`):
   ```bash
   cp .env.dist .env
   # Set DISCORD_BOT_TOKEN (required)
   ```

3. Start:
   ```bash
   docker-compose up -d
   ```

4. In Discord, run `/setup` to configure the organizer role, log channel, and language.

### Manual

1. Clone and install dependencies:
   ```bash
   pip install discord.py>=2.0.0 python-dotenv>=0.19.2 aiohttp>=3.8.1 pynacl>=1.5.0
   ```

2. Create `.env` and start the bot:
   ```bash
   cp .env.dist .env
   cd bot
   python bot.py
   ```

3. In Discord, run `/setup` to configure the bot.

## Configuration

### Environment Variables (.env)

| Variable | Description | Default |
|---|---|---|
| `DISCORD_BOT_TOKEN` | Bot token from the Developer Portal | (required) |
| `ADMIN_IDS` | Comma-separated Discord user IDs (superadmin, bypass all checks) | (optional) |
| `DEBUG_MODE` | Enable debug logging | `false` |
| `EVENT_DEFAULT_DATE` | Pre-filled date in event creation modal | `last_sunday` |
| `EVENT_DEFAULT_TIME` | Pre-filled time in event creation modal | `20:00` |
| `EVENT_DEFAULT_REG_START` | Pre-filled registration start in event creation modal | (empty) |
| `EVENT_TIMEZONE` | Timezone for ICS calendar export (must match the bot's local time); falls back to `TZ` | `Europe/Berlin` |
| `PUID` / `PGID` | Host user/group ID for Docker file permissions | `1000` |

### Per-Guild Settings (via `/setup` and `/config_defaults`)

| Setting | Default |
|---|---|
| Language | `de` |
| Infantry squads | `14` |
| Infantry squad size | `6` |
| Vehicle squad size | `2` |
| Heli squad size | `1` |
| Max vehicle squads | `6` |
| Max heli squads | `2` |
| Max caster slots | `2` |
| Max squads per user | `1` |
| Registration countdown | `60` seconds |
| Caster registration | enabled |

## Data Structure

```python
{
    "name": "My Event",
    "date": "15.04.2026",
    "time": "20:00",
    "description": "Event description",
    "max_infantry_squads": 14,
    "large_infantry_squads": {},
    "infantry_squad_size": 6,
    "vehicle_squad_size": 2,
    "heli_squad_size": 1,
    "max_player_slots": 96,        # derived: seats of all squad types
    "server_max_players": 98,      # derived: max_player_slots + max_caster_slots
    "max_caster_slots": 2,
    "max_vehicle_squads": 6,
    "max_heli_squads": 2,
    "max_squads_per_user": 3,
    "player_slots_used": 42,
    "caster_slots_used": 1,
    "registration_open": True,
    "is_closed": False,
    "registration_start_time": "2026-04-15T19:00:00",
    "duration_minutes": 120,
    "spawn_offset_minutes": 5,
    "recurrence": {"type": "every_weeks", "interval": 1},
    "countdown_seconds": 60,
    "countdown_sent": False,
    "countdown_message_id": None,
    "ping_on_open": True,
    "ping_message_ids": [123456789],
    "event_reminder_minutes": 30,
    "event_reminder_sent": False,
    "embed_image_url": "https://cdn.discordapp.com/...",
    "squad_rep_role_ids": [123456],
    "squad_rep_user_ids": ["789012"],
    "community_rep_role_ids": [234567],
    "community_rep_user_ids": [],
    "caster_role_ids": [345678],
    "caster_user_ids": [],
    "caster_community_role_ids": [456789],
    "caster_community_user_ids": ["567890"],
    "squads": {
        "Alpha": {"type": "infantry", "size": 6, "id": "abc123", "rep_name": "PlayerName"},
        "Panzer1": {"type": "vehicle", "size": 2, "id": "def456", "rep_name": "PlayerName"}
    },
    "casters": {"123456": {"name": "CasterName", "id": "123456"}},
    "caster_stream_links_enabled": True,
    "caster_stream_urls": {"123456": "https://twitch.tv/castername"},
    "infantry_waitlist": [("Bravo", "infantry", 6, "jkl012", "PlayerName")],
    "vehicle_waitlist": [],
    "heli_waitlist": [],
    "caster_waitlist": [("789012", "CasterName2")]
}
```
