"""Rebuild the drives / deflections leaderboards, test threshold sensitivity,
compute percentiles and the 2025-26 -> 2026-27 growth ranking.

Input: data/league_players_2026-27_tracking.csv
  - NBA.com stats API (leaguedashptstats Drives/Passing/Possessions,
    leaguehustlestatsplayer, leaguedashplayerstats Base/Advanced/Misc), PerMode=Totals,
    Regular Season 2026-27, pulled 20 Dec 2026 (games through 19 Dec 2026).
  - Players with GP >= 15 and >= 15 MPG (270 players). prev_* = same player's 2025-26 totals.
Outputs: data/scatter_drives_deflections.csv, data/rankings_summary.json
Run: python3 code/rankings_and_scatter.py
"""
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "league_players_2026-27_tracking.csv")
F = "Cooper Flagg"

df["mpg"] = df["min"] / df.gp
for k in ["drives", "deflections", "stl", "blk", "fta", "potential_ast", "pts_paint", "fouls_drawn", "contested_shots"]:
    df[f"{k}_pg"] = df[k] / df.gp
    df[f"{k}_36"] = df[k] / df["min"] * 36
    df[f"{k}_100"] = df[k] / df["poss"] * 100
df["stocks_defl_36"] = (df.stl + df.blk + df.deflections) / df["min"] * 36


def rank_of(sub, col, name=F):
    s = sub.sort_values(col, ascending=False).reset_index(drop=True)
    i = s.index[s.name == name]
    return (int(i[0]) + 1) if len(i) else None


def topn(sub, col, n):
    return sub.sort_values(col, ascending=False).head(n)


summary = {"n_file": len(df), "thresholds": {}}
thresholds = {
    "gp15_mpg15 (file)": (15, 15),
    "gp15_mpg20": (15, 20),
    "gp20_mpg15": (20, 15),
    "gp19_mpg15 (~70% of team games)": (19, 15),
    "gp15_mpg25": (15, 25),
}
for lab, (g, m) in thresholds.items():
    sub = df[(df.gp >= g) & (df.mpg >= m)]
    res = {"n": len(sub)}
    for per in ["pg", "36", "100"]:
        d, f = f"drives_{per}", f"deflections_{per}"
        res[per] = {
            "flagg_drives_rank": rank_of(sub, d), "flagg_defl_rank": rank_of(sub, f),
            "drives_top10": [f"{r.name} {getattr(r, d):.2f}" for r in topn(sub, d, 10).itertuples()],
            "defl_top12": [f"{r.name} {getattr(r, f):.2f}" for r in topn(sub, f, 12).itertuples()],
        }
        # who is in both top-N, for N = 8..15
        both = {}
        for N in range(8, 16):
            a = set(topn(sub, d, N).name)
            b = set(topn(sub, f, N).name)
            both[N] = sorted(a & b)
        res[per]["in_both_topN"] = both
    # percentiles (higher = better)
    for col in ["drives_pg", "deflections_pg", "drives_36", "deflections_36", "stl_pg", "fta_36",
                "potential_ast_pg", "stocks_defl_36", "contested_shots_36"]:
        res.setdefault("flagg_percentile", {})[col] = round(float(sub[col].rank(pct=True)[sub.name == F].iloc[0]) * 100, 1)
    summary["thresholds"][lab] = res

# Growth 2025-26 -> 2026-27 (per 36), players with >= 20 MPG both seasons, >= 40 GP last season
g = df[(df.gp >= 15) & (df.mpg >= 20) & (df.prev_gp >= 40) & (df.prev_min / df.prev_gp >= 20)].copy()
for k in ["fta", "deflections", "potential_ast", "drives", "stl"]:
    g[f"d_{k}"] = g[k] / g["min"] * 36 - g[f"prev_{k}"] / g["prev_min"] * 36
growth = {"n": len(g)}
for k in ["fta", "deflections", "potential_ast", "drives", "stl"]:
    c = f"d_{k}"
    growth[k] = {"flagg_rank": rank_of(g, c), "flagg_delta_per36": round(float(g.loc[g.name == F, c].iloc[0]), 2),
                 "top5": [f"{r.name} {getattr(r, c):+.2f}" for r in topn(g, c, 5).itertuples()]}
for N in (3, 5, 10):
    sets = [set(topn(g, f"d_{k}", N).name) for k in ["fta", "deflections", "potential_ast"]]
    growth[f"top{N}_in_all_three"] = sorted(set.intersection(*sets))
summary["growth_per36"] = growth

# Scatter export: every eligible player (file = GP>=15, MPG>=15)
cols = ["id", "name", "team", "gp", "mpg", "drives_pg", "deflections_pg", "drives_36", "deflections_36",
        "drives_100", "deflections_100", "stl_pg", "blk_pg", "fta_36", "potential_ast_pg", "stocks_defl_36",
        "usg_pct", "ast_pct", "ts_pct"]
out = df[cols].copy()
out["highlight"] = out.name.map({F: "flagg", "Luka Dončić": "label", "Shai Gilgeous-Alexander": "label",
                                 "Dyson Daniels": "label", "Franz Wagner": "label", "Nikola Jokić": "label"}).fillna("")
out.round(3).to_csv(ROOT / "data" / "scatter_drives_deflections.csv", index=False)
(ROOT / "data" / "rankings_summary.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False))
print(json.dumps(summary["growth_per36"], indent=1, ensure_ascii=False))
t = summary["thresholds"]["gp15_mpg15 (file)"]
print({p: (t[p]["flagg_drives_rank"], t[p]["flagg_defl_rank"], t[p]["in_both_topN"]) for p in ["pg", "36", "100"]})
print(t["flagg_percentile"])
for lab, r in summary["thresholds"].items():
    print(lab, r["n"], r["pg"]["flagg_drives_rank"], r["pg"]["flagg_defl_rank"], r["pg"]["in_both_topN"][10], r["36"]["flagg_drives_rank"], r["36"]["flagg_defl_rank"])
