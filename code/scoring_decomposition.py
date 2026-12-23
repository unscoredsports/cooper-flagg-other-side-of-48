"""Where did Cooper Flagg's +5.6 PPG come from? (2025-26 -> 2026-27, through 19 Dec 2026)

Input: data/flagg_gamelog_bref.csv (Basketball-Reference game logs, transcribed and
checked against BRef season totals). Run from the project folder:
    python3 code/scoring_decomposition.py
"""
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
d = pd.read_csv(ROOT / "data" / "flagg_gamelog_bref.csv")

out = {}
for season, g in d.groupby("season"):
    t = g.sum(numeric_only=True)
    n = len(g)
    fg2, fg2a = t.fg - t.fg3, t.fga - t.fg3a
    tsa = t.fga + 0.44 * t.fta
    out[season] = dict(
        games=n, min=t["min"], pts=t.pts,
        pts2_pg=2 * fg2 / n, pts3_pg=3 * t.fg3 / n, ft_pg=t.ft / n, pts_pg=t.pts / n,
        fg2a_pg=fg2a / n, fg3a_pg=t.fg3a / n, fta_pg=t.fta / n,
        fg2_pct=fg2 / fg2a, fg3_pct=t.fg3 / t.fg3a, ft_pct=t.ft / t.fta,
        ts=t.pts / (2 * tsa), tsa_per36=tsa / t["min"] * 36, pts_per36=t.pts / t["min"] * 36,
        min_pg=t["min"] / n, ftr=t.fta / t.fga,
    )

r, s = out["2025-26"], out["2026-27"]
delta = s["pts_pg"] - r["pts_pg"]
parts = {k: s[k] - r[k] for k in ("pts2_pg", "pts3_pg", "ft_pg")}
shares = {k: v / delta for k, v in parts.items()}

# Volume vs efficiency vs minutes (per-game points = min/36 * TSA/36-rate * 2*TS)
def ppg(m, rate, ts):
    return m / 36 * rate * 2 * ts

base = ppg(r["min_pg"], r["tsa_per36"], r["ts"])
step_min = ppg(s["min_pg"], r["tsa_per36"], r["ts"]) - base
step_vol = ppg(s["min_pg"], s["tsa_per36"], r["ts"]) - ppg(s["min_pg"], r["tsa_per36"], r["ts"])
step_eff = ppg(s["min_pg"], s["tsa_per36"], s["ts"]) - ppg(s["min_pg"], s["tsa_per36"], r["ts"])

# Free throws split: more attempts vs better FT%
ft_from_attempts = (s["fta_pg"] - r["fta_pg"]) * r["ft_pct"]
ft_from_pct = s["fta_pg"] * (s["ft_pct"] - r["ft_pct"])

result = dict(
    seasons=out,
    delta_ppg=delta,
    by_shot_type_ppg=parts,
    by_shot_type_share=shares,
    sequential_decomposition_ppg=dict(minutes=step_min, scoring_volume=step_vol, efficiency=step_eff,
                                      check=step_min + step_vol + step_eff),
    free_throws_ppg=dict(more_attempts=ft_from_attempts, better_ft_pct=ft_from_pct),
    note="Sequential decomposition order: minutes -> volume (TSA per 36) -> efficiency (TS%). "
         "Changing the order moves ~0.1-0.2 ppg between components; conclusions unchanged.",
)
(ROOT / "data" / "scoring_decomposition.json").write_text(json.dumps(result, indent=2))
print(json.dumps(result, indent=2))
