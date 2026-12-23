"""Every number in report.md that is not already produced by scoring_decomposition.py
or rankings_and_scatter.py. Writes data/article_results.json. Seed 7.
Run: python code/article_analysis.py
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

D = Path(__file__).resolve().parents[1] / "data"
R, Y = "2025-26", "2026-27"
rng = np.random.default_rng(7)
out = {}

drives = pd.read_csv(D / "flagg_drives_by_game.csv")
box = pd.read_csv(D / "flagg_gamelog_bref.csv")
g = drives.merge(box, left_on=["season", "date_us"], right_on=["season", "date"], validate="1:1")
assert len(g) == len(box) == len(drives)
S = {s: x.reset_index(drop=True) for s, x in g.groupby("season")}

# 1. League context: drives per team-game, and the implied scale change
lg = pd.read_csv(D / "league_drives_by_season.csv").set_index("season")
lg["per_team_game"] = lg.drives / lg.team_games
lg["pass_share"] = lg.drive_passes / lg.drives
scale = lg.per_team_game[R] / lg.per_team_game[Y]
out["league"] = {"drives_per_team_game": lg.per_team_game.round(2).to_dict(),
                 "pass_share": lg.pass_share.round(4).to_dict(),
                 "change": lg.per_team_game[Y] / lg.per_team_game[R] - 1, "scale_factor": scale}
mo = pd.read_csv(D / "league_drives_by_month.csv")
mo["v"] = mo.drives / mo.team_games
out["league"]["monthly_range"] = {s: [round(x.v.min(), 1), round(x.v.max(), 1)] for s, x in mo.groupby("season")}

# 2. Flagg: on-drive and off-drive production, as recorded and with the league scale applied
pg = {s: {k: x[k].sum() / len(x) for k in ["drives", "drive_passes", "drive_pts", "drive_fta", "drive_ast", "pts", "fta", "ast"]}
      for s, x in S.items()}
out["flagg_per_game"] = pg
out["flagg_drives_per36"] = {s: x.drives.sum() / x["min"].sum() * 36 for s, x in S.items()}
out["flagg_drives_change"] = {"recorded": pg[Y]["drives"] / pg[R]["drives"] - 1,
                              "league_scaled": pg[Y]["drives"] * scale / pg[R]["drives"] - 1}
out["share_of_growth_on_drives"] = {}
for tot, on in [("pts", "drive_pts"), ("fta", "drive_fta"), ("ast", "drive_ast")]:
    d = pg[Y][tot] - pg[R][tot]
    out["share_of_growth_on_drives"][tot] = {"growth": d, "on_drive_recorded": pg[Y][on] - pg[R][on],
                                             "share_recorded": (pg[Y][on] - pg[R][on]) / d,
                                             "share_league_scaled": (pg[Y][on] * scale - pg[R][on]) / d}

# 3. Pass share per drive: size of the change, bootstrap by game, permutation of games across seasons
def rate(x, i):
    return x.drive_passes.values[i].sum() / x.drives.values[i].sum()

a, b, allg = S[R], S[Y], g
obs = rate(b, slice(None)) - rate(a, slice(None))
bs = [rate(b, rng.integers(0, len(b), len(b))) - rate(a, rng.integers(0, len(a), len(a))) for _ in range(20_000)]
hits = 0
for _ in range(20_000):
    q = rng.permutation(len(allg))
    hits += abs(rate(allg, q[:len(b)]) - rate(allg, q[len(b):])) >= obs
p1 = rate(b, slice(None))
out["pass_share"] = {R: rate(a, slice(None)), Y: p1, "diff": obs, "ci95": np.percentile(bs, [2.5, 97.5]).tolist(),
                     "perm_p": (hits + 1) / 20_001,
                     "extra_passes_per_game_vs_rookie_rate": (b.drive_passes.sum() - rate(a, slice(None)) * b.drives.sum()) / len(b),
                     "by_half_rookie": [rate(a, slice(0, 35)), rate(a, slice(35, 70))],
                     "by_half_year2": [rate(b, slice(0, len(b) // 2)), rate(b, slice(len(b) // 2, None))]}

# 4. Are Philadelphia and Chicago surprising? 200,000 seasons with one fixed pass share (same drives per game)
r = (b.drive_passes / b.drives).values
i = int(b.index[b.date_us == "2026-12-19"][0])
sim = rng.binomial(b.drives.values, p1, (200_000, len(b))) / b.drives.values
gaps = np.abs(np.diff(sim, axis=1))
gap = abs(r[i] - r[i - 1])
out["two_games"] = {"phi": r[i - 1], "chi": r[i], "gap": gap,
                    "rank_low_chi": int((r <= r[i]).sum()), "rank_high_phi": int((r >= r[i - 1]).sum()),
                    "p_this_pair": float((gaps[:, i - 1] >= gap - 1e-9).mean()),
                    "p_any_consecutive_pair": float((gaps.max(1) >= gap - 1e-9).mean()),
                    "sd_observed": float(r.std()), "sd_fixed_rate_model": float(np.sqrt(sim.var(1).mean())),
                    "p_spread_at_least_observed": float((sim.var(1) >= r.var()).mean())}

# 5. When did it start? Per-36 rates by stretch, with game bootstrap on the season change
def per36(x, k):
    return x[k].sum() / x["min"].sum() * 36

out["timing_per36"] = {k: {"rookie_first44": per36(a[:44], k), "rookie_last26": per36(a[44:], k), "rookie": per36(a, k),
                           "year2": per36(b, k)} for k in ["fta", "ast", "pts", "tov"]}
out["change_per36_ci95"] = {}
for k in ["fta", "ast"]:
    v = []
    for _ in range(20_000):
        x, y = rng.integers(0, len(a), len(a)), rng.integers(0, len(b), len(b))
        v.append(b[k].values[y].sum() / b["min"].values[y].sum() * 36 - a[k].values[x].sum() / a["min"].values[x].sum() * 36)
    out["change_per36_ci95"][k] = [per36(b, k) - per36(a, k), *np.percentile(v, [2.5, 97.5]).tolist()]

# 6. League growth rankings under several eligibility rules; pass-share growth among regular drivers
l = pd.read_csv(D / "league_players_2026-27_tracking.csv").merge(pd.read_csv(D / "league_drive_passes_2025-26.csv")[["id", "prev_drive_passes"]], on="id", how="left")
F = "Cooper Flagg"
rk = lambda t, c: int(t[c].rank(ascending=False)[t.name == F].iloc[0])
out["growth_ranks"] = {}
for gp, mpg, pgp in [(15, 20, 40), (15, 15, 40), (20, 20, 40), (15, 25, 40), (15, 20, 55), (20, 25, 50)]:
    e = l[(l.gp >= gp) & (l["min"] / l.gp >= mpg) & (l.prev_gp >= pgp) & (l.prev_min / l.prev_gp >= mpg)].copy()
    res = {"n": len(e)}
    for k in ["fta", "potential_ast", "deflections", "drives"]:
        e["d_" + k] = e[k] / e["min"] * 36 - e["prev_" + k] / e.prev_min * 36
        res[k] = rk(e, "d_" + k)
    out["growth_ranks"][f"gp{gp}_mpg{mpg}_prevgp{pgp}"] = res
    if (gp, mpg, pgp) == (15, 20, 40):
        out["growth_top3"] = {k: e.nlargest(3, "d_" + k)[["name", "d_" + k]].round(3).values.tolist() for k in ["fta", "potential_ast", "deflections"]}
        ch = e.drives / e["min"] / (e.prev_drives / e.prev_min) - 1
        out["drives_per36_change_159"] = {"median": ch.median(), "share_down": float((ch < 0).mean())}
        e["d_pass"] = e.drive_passes / e.drives - e.prev_drive_passes / e.prev_drives
        out["pass_share_growth_rank"] = {}
        for lo in (8, 10, 12):
            h = e[(e.prev_drives / e.prev_gp >= lo) & (e.drives / e.gp >= .8 * lo)]
            out["pass_share_growth_rank"][f"min_{lo}_drives"] = [rk(h, "d_pass"), len(h), float(h.d_pass.median())]

(D / "article_results.json").write_text(json.dumps(out, indent=1, default=float, ensure_ascii=False))
print(json.dumps(out, indent=1, default=float, ensure_ascii=False))
