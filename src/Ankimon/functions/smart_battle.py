"""Smart Battle switch (``battle.smart_battle``).

When on, the active Pokémon always uses its strongest move
(``smart_move_selection``) and, at each new wild encounter, the best team
member for the matchup is sent out (``smart_team_switch``).

Unlike ``controls.allow_to_choose_moves``, it does not reduce XP.
"""


def _truthy(value):
    return value is True or str(value).strip().lower() in ("true", "1")


def smart_battle_enabled(settings):
    try:
        return _truthy(settings.get("battle.smart_battle", False))
    except Exception:
        return False


def reduced_xp(settings):
    """True when the 50% XP penalty applies: Allow Choosing Moves only."""
    try:
        return _truthy(settings.get("controls.allow_to_choose_moves", False))
    except Exception:
        return False
