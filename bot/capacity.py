"""Pure capacity model: infantry buckets, seat totals and size-change mapping.

No imports from utils/bot/database/discord/i18n — everything here works on
plain event/config dicts so any layer can use it.
"""

import re

MAX_SQUAD_PLAYERS = 9  # hard in-game limit — no squad can hold more players

REFIT_KEYS = ("max_infantry_squads", "large_infantry_squads", "infantry_squad_size",
              "vehicle_squad_size", "heli_squad_size", "max_vehicle_squads", "max_heli_squads")

# Shared defaults for partial events (used by seat math and config snapshots).
_DEFAULTS = {"infantry_squad_size": 6, "vehicle_squad_size": 2, "heli_squad_size": 1,
             "max_infantry_squads": 0, "max_vehicle_squads": 0, "max_heli_squads": 0,
             "max_caster_slots": 0}

_EMPTY_WORDS = {"", "leer", "empty", "none"}
_PAIR_RE = re.compile(r"(\d+):(\d+)")


def _get(cfg: dict, key: str) -> int:
    return cfg.get(key, _DEFAULTS[key])


def large_squads(cfg: dict) -> dict[int, int]:
    """Configured large infantry squads as {size: count}; int keys, counts > 0 only.

    Accepts str or int keys (JSON turns int keys into strings).
    """
    raw = cfg.get("large_infantry_squads") or {}
    out = {int(k): int(v) for k, v in raw.items()}
    return {k: out[k] for k in sorted(out) if out[k] > 0}


def infantry_buckets(cfg: dict) -> dict[int, int]:
    """{normal_size: count, **large} — normal first, then large ascending."""
    return {_get(cfg, "infantry_squad_size"): _get(cfg, "max_infantry_squads"), **large_squads(cfg)}


def infantry_bucket_of(cfg: dict, size: int) -> int:
    """Bucket a registered squad of `size` belongs to: its own size if configured large, else normal."""
    return size if size in large_squads(cfg) else _get(cfg, "infantry_squad_size")


def player_seats(cfg: dict) -> int:
    inf = sum(count * size for size, count in infantry_buckets(cfg).items())
    veh = _get(cfg, "max_vehicle_squads") * _get(cfg, "vehicle_squad_size")
    heli = _get(cfg, "max_heli_squads") * _get(cfg, "heli_squad_size")
    return inf + veh + heli


def recalc_seats(event: dict) -> None:
    event["max_player_slots"] = player_seats(event)
    event["server_max_players"] = event["max_player_slots"] + _get(event, "max_caster_slots")


def legacy_infantry_squad_count(cfg: dict) -> int:
    """Infantry squad count implied by the old server_max_players formula (even when >= 2)."""
    size = cfg.get("infantry_squad_size", 6)
    if size <= 0:
        return 0
    free = (cfg.get("server_max_players", 100) - cfg.get("max_caster_slots", 2)
            - cfg.get("max_vehicle_squads", 6) * cfg.get("vehicle_squad_size", 2)
            - cfg.get("max_heli_squads", 2) * cfg.get("heli_squad_size", 1))
    n = max(0, free // size)
    return n - n % 2 if n >= 2 else n


def _round_up_even(n: int) -> int:
    return n + n % 2


def migrate_event_capacity(event: dict) -> None:
    """Convert a legacy server_max_players event to explicit infantry squad counts.

    No-op once max_infantry_squads is present. Old "don't waste slots" squads
    (registered above the normal size) become large squads; counts are rounded
    up to even so no registered squad is ever over capacity.
    """
    # ponytail: one-time migration — safe to delete once every live event has been saved on this code
    if "max_infantry_squads" in event:
        return
    old_cap = legacy_infantry_squad_count(event)
    normal = event.get("infantry_squad_size", 6)
    registered = [d.get("size", normal) for d in (event.get("squads") or {}).values()
                  if d.get("type") == "infantry"]
    large: dict[int, int] = {}
    if event.get("dont_waste_slots"):
        for size in {s for s in registered if s > normal}:
            large[size] = _round_up_even(registered.count(size))
    registered_normal = sum(1 for s in registered if s not in large)
    event["max_infantry_squads"] = _round_up_even(max(old_cap - sum(large.values()), registered_normal))
    event["large_infantry_squads"] = {str(k): large[k] for k in sorted(large)}
    for key in ("dont_waste_slots", "dont_waste_allowed_sizes", "dont_waste_max_squads"):
        event.pop(key, None)
    recalc_seats(event)


def parse_large_squads(text: str) -> dict[int, int] | None:
    """Parse "7:2, 9:2" into {7: 2, 9: 2}; empty words -> {}; malformed or duplicate size -> None."""
    text = text.strip()
    if text.lower() in _EMPTY_WORDS:
        return {}
    out: dict[int, int] = {}
    for token in re.split(r"[,\s]+", text):
        m = _PAIR_RE.fullmatch(token)
        if not m or int(m[1]) in out:
            return None
        out[int(m[1])] = int(m[2])
    return dict(sorted(out.items()))


def format_large_squads(large: dict) -> str:
    return ", ".join(f"{k}:{large[k]}" for k in sorted(large))


def large_squads_error(large: dict[int, int], normal_size: int, even: bool = True) -> str | None:
    """i18n key of the first validation problem, or None when the large squads are valid.

    `even` requires an even count per size (rep mode: both teams get the same number).
    """
    if any(k <= normal_size or k > MAX_SQUAD_PLAYERS for k in large):
        return "edit.large_squads_size_invalid"
    if any(v <= 0 for v in large.values()):
        return "edit.large_squads_count_zero"
    if even and any(v % 2 for v in large.values()):
        return "edit.large_squads_count_odd"
    return None


def capacity_config(event: dict) -> dict:
    """Snapshot of every capacity-relevant setting (large squads normalised to int keys)."""
    snap = {k: _get(event, k) for k in _DEFAULTS}
    snap["large_infantry_squads"] = large_squads(event)
    return snap


def size_changes(before: dict, after: dict) -> dict[tuple[str, int], int | None]:
    """Map (squad_type, old_size) -> new size (None = large size removed) between two snapshots."""
    out: dict[tuple[str, int], int | None] = {}
    for t in ("vehicle", "heli"):
        if before[f"{t}_squad_size"] != after[f"{t}_squad_size"]:
            out[(t, before[f"{t}_squad_size"])] = after[f"{t}_squad_size"]
    bn, an = before["infantry_squad_size"], after["infantry_squad_size"]
    bl, al = before["large_infantry_squads"], after["large_infantry_squads"]
    if bn != an:  # normal size edit; large sizes gone from `after` merged into normal
        out[("infantry", bn)] = an
        out.update({("infantry", k): an for k in bl if k not in al})
    elif set(bl) != set(al):  # large-squads text edit
        old, new = sorted(bl), sorted(al)
        if len(old) == len(new):
            out.update({("infantry", k): k2 for k, k2 in zip(old, new) if k != k2})
        else:
            out.update({("infantry", k): None for k in old if k not in al})
    return out


def format_infantry_layout(cfg: dict) -> str:
    return " + ".join(f"{count} × {size}" for size, count in infantry_buckets(cfg).items())
