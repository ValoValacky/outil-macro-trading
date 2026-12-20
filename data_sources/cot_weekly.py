"""COT : une seule ligne par semaine.

Depuis le 16/12/2026 la CFTC publie le COT deux fois par semaine (mercredi = positions du lundi,
vendredi = positions du mercredi, 15h30 heure de New York). Tous nos calculs comptent les
« semaines » en lignes (variation sur 4 semaines, fenetre de 13 ou 26 semaines, percentiles...).
On garde donc, pour chaque semaine ISO, le rapport le plus recent ; l'historique d'avant (un
rapport par semaine, positions du mardi) est inchange.
"""
from __future__ import annotations

from datetime import date


def one_row_per_week(rows: list[dict], n: int | None = None, key: str = "report_date_as_yyyy_mm_dd") -> list[dict]:
    """Lignes brutes de l'API CFTC -> une ligne par semaine (la plus recente), du plus recent au plus ancien."""
    best: dict[tuple[int, int], dict] = {}
    for row in rows:
        d = date.fromisoformat(row[key][:10])
        k = tuple(d.isocalendar()[:2])
        if k not in best or best[k][key][:10] < row[key][:10]:
            best[k] = row
    out = sorted(best.values(), key=lambda r: r[key][:10], reverse=True)
    return out if n is None else out[:n]
