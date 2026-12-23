"""Figures for report.md. Run after article_analysis.py. Writes figures/*.png."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import font_manager as fm

ROOT = Path(__file__).resolve().parents[1]
D, FIG = ROOT / "data", ROOT / "figures"
FIG.mkdir(exist_ok=True)
FONTS = ROOT / "fonts"  # optional: put Inter.ttf and InterTight.ttf here, otherwise system fonts are used
if (FONTS / "Inter.ttf").exists():
    fm.fontManager.addfont(str(FONTS / "Inter.ttf"))
    plt.rcParams["font.family"] = "Inter"
INK, MUTED, GREY, LIGHT, ACC = "#16171A", "#6E6E77", "#A9A9B1", "#D3D3D8", "#D9660A"
plt.rcParams.update({"font.size": 10.5, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#B8B8BE",
                     "axes.labelcolor": "#3A3A40", "xtick.color": "#5A5A62", "ytick.color": "#5A5A62", "axes.grid": True,
                     "grid.color": "#ECECEF", "grid.linewidth": .8, "axes.axisbelow": True, "savefig.dpi": 200})
R, Y = "2025-26", "2026-27"
res = json.loads((D / "article_results.json").read_text())
SRC = "Source: NBA.com tracking, games through 19 Dec 2026."


def finish(fig, name, title, note, top=.86, bottom=.2, **kw):
    fig.subplots_adjust(top=top, bottom=bottom, left=kw.get("left", .09), right=kw.get("right", .97), wspace=kw.get("wspace", .3))
    x = kw.get("left", .09)
    fig.text(x, .955, title, fontsize=12.5, color=INK, va="center")
    fig.text(x, .025, note, fontsize=8.3, color=MUTED, va="bottom", linespacing=1.4)
    fig.savefig(FIG / name)
    plt.close(fig)


g = pd.read_csv(D / "flagg_drives_by_game.csv")
g["share"] = g.drive_passes / g.drives * 100
b = g[g.season == Y].reset_index(drop=True)

# Fig 1: every 2026-27 game, share of drives ending in a pass
fig, ax = plt.subplots(figsize=(8, 4.5))
hot = b.date_us.isin(["2026-12-17", "2026-12-19"])
ax.scatter(b.index + 1, b.share, s=b.drives * 7, color=np.where(hot, ACC, GREY), edgecolor="white", lw=1.2, zorder=3)
sr, sy = res["pass_share"][R] * 100, res["pass_share"][Y] * 100
n = len(b)
ax.set_xlim(0, n + 5.2); ax.set_ylim(0, 80)
ax.plot([0, n + .8], [sy, sy], color=INK, lw=1.4)
ax.plot([0, n + .8], [sr, sr], color=INK, lw=1.4, ls=(0, (4, 3)))
ax.text(n + 1.1, sy, f"2026/27: {sy:.1f}%", va="center", fontsize=9.3, color=INK)
ax.text(n + 1.1, sr, f"2025/26: {sr:.1f}%", va="center", fontsize=9.3, color=INK)
i, j = b.index[b.date_us == "2026-12-17"][0], b.index[b.date_us == "2026-12-19"][0]
ax.annotate("Philadelphia, 17 Dec\n15 passes on 23 drives", (i + 1, b.share[i]), xytext=(i - .6, 74.5), ha="right", va="center", fontsize=9.3, color=INK, arrowprops=dict(arrowstyle="-", color=MUTED, lw=.8, shrinkB=7))
ax.annotate("Chicago, 19 Dec\n5 passes on 23 drives", (j + 1, b.share[j]), xytext=(j - 1.6, 11), ha="right", va="center", fontsize=9.3, color=INK, arrowprops=dict(arrowstyle="-", color=MUTED, lw=.8, shrinkB=7))
ax.set_xticks([1, 5, 10, 15, 20, 25]); ax.set_xlabel("Game of the 2026/27 season"); ax.set_ylabel("Passes out of drives, share of drives (%)"); ax.grid(axis="x", visible=False)
finish(fig, "fig1_pass_share_by_game.png", "Two days apart, at opposite ends of the same season", "Each dot is a game, sized by number of drives. " + SRC, right=.985)

# Fig 2: league drives per team-game, five seasons; and the change for the 159 players with Flagg marked
lg = pd.read_csv(D / "league_drives_by_season.csv")
l = pd.read_csv(D / "league_players_2026-27_tracking.csv")
e = l[(l.gp >= 15) & (l["min"] / l.gp >= 20) & (l.prev_gp >= 40) & (l.prev_min / l.prev_gp >= 20)].copy()
ch = ((e.drives / e["min"]) / (e.prev_drives / e.prev_min) - 1) * 100
fig, (a1, a2) = plt.subplots(1, 2, figsize=(8, 4.1))
v = lg.drives / lg.team_games
a1.bar(lg.season.str.replace("-", "/"), v, width=.62, color=[LIGHT] * 3 + [GREY, INK])
for k, y in enumerate(v): a1.text(k, y + 1, f"{y:.1f}", ha="center", fontsize=9.3, color=INK)
a1.set_ylim(0, 82); a1.grid(axis="x", visible=False); a1.tick_params(axis="x", labelsize=8.6)
a1.set_title("Recorded drives per team, per game", loc="left", fontsize=10, color=INK)
a2.hist(ch, bins=np.arange(-80, 81, 10), color=LIGHT, edgecolor="white", lw=1.5)
f = float(ch[e.name == "Cooper Flagg"].iloc[0]); m = float(ch.median())
top = 44
a2.set_ylim(0, top); a2.set_xlim(-70, 60)
a2.plot([m, m], [0, 36], color=INK, lw=1.4, ls=(0, (4, 3))); a2.text(m - 2, 37.5, f"Median {m:.0f}%".replace("-", "−"), ha="center", fontsize=9.3, color=INK)
a2.plot([f, f], [0, 29], color=ACC, lw=2.2); a2.text(f + 2, 28, f"Flagg +{f:.1f}%", ha="left", va="center", fontsize=9.3, color=INK)
a2.set_xticks([-60, -40, -20, 0, 20, 40, 60], ["−60%", "−40%", "−20%", "0", "+20%", "+40%", "+60%"], fontsize=8.6)
a2.set_ylabel("Players"); a2.grid(axis="x", visible=False)
a2.set_title(f"Change in drives per 36 min, {len(e)} players", loc="left", fontsize=10, color=INK)
print("outside hist range:", int(((ch < -70) | (ch > 60)).sum()), "max bin", np.histogram(ch, np.arange(-80, 81, 10))[0].max())
finish(fig, "fig2_league_drives.png", "The league’s drive count fell by a fifth. Flagg’s did not", "Left: all 30 teams; 2026/27 through 19 Dec. Right: 2025/26 to 2026/27, players with 20+ minutes a game in both seasons;\n4 of the 159 fall outside the range shown. " + SRC, top=.8)

# Fig 3: on-drive vs off-drive production
pg = res["flagg_per_game"]
fig, axs = plt.subplots(1, 3, figsize=(8, 4.2))
for ax, (tot, on, lab) in zip(axs, [("pts", "drive_pts", "Points"), ("fta", "drive_fta", "Free throw attempts"), ("ast", "drive_ast", "Assists")]):
    hi = pg[Y][tot]
    for k, s in enumerate([R, Y]):
        o, t = pg[s][on], pg[s][tot]
        ax.bar(k, o, width=.6, color=GREY, edgecolor="white", lw=1.5); ax.bar(k, t - o, bottom=o, width=.6, color=ACC, edgecolor="white", lw=1.5)
        ax.text(k, o / 2, f"{o:.1f}", ha="center", va="center", fontsize=9.5, color=INK)
        ax.text(k, o + (t - o) / 2, f"{t - o:.1f}", ha="center", va="center", fontsize=9.5, color="white", fontweight="bold")
        ax.text(k, t + hi * .02, f"{t:.1f}", ha="center", va="bottom", fontsize=9.5, color=INK)
    ax.set_xticks([0, 1], ["2025/26", "2026/27"]); ax.set_ylim(0, hi * 1.12); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    ax.set_title(lab, loc="left", fontsize=10, color=INK)
h = [plt.Rectangle((0, 0), 1, 1, color=ACC), plt.Rectangle((0, 0), 1, 1, color=GREY)]
fig.legend(h, ["Everything else", "On drives"], loc="upper left", bbox_to_anchor=(.035, .925), ncol=2, frameon=False, fontsize=9.3)
finish(fig, "fig3_on_off_drives.png", "Most of the growth sits outside his drives", "Per game, as recorded. Totals from Basketball-Reference, drive production from NBA.com tracking, through 19 Dec 2026.\nThe tracking count itself changed between seasons: see the adjusted split in Section 4.3.", top=.78, left=.045, wspace=.15)

# Fig 4: growth scatter
e["x"] = e.fta / e["min"] * 36 - e.prev_fta / e.prev_min * 36
e["y"] = e.potential_ast / e["min"] * 36 - e.prev_potential_ast / e.prev_min * 36
fig, ax = plt.subplots(figsize=(8, 5))
fl = e.name == "Cooper Flagg"
ax.axhline(0, color="#B8B8BE", lw=1); ax.axvline(0, color="#B8B8BE", lw=1)
ax.scatter(e.x[~fl], e.y[~fl], s=38, color=GREY, edgecolor="white", lw=.8, zorder=3)
ax.scatter(e.x[fl], e.y[fl], s=110, color=ACC, edgecolor="white", lw=1.2, zorder=4)
for nm, dx, dy, ha in [("Cooper Flagg", -.14, 0, "right"), ("Stephen Curry", 0, -.46, "center"), ("Egor Dëmin", -.12, 0, "right"), ("Ausar Thompson", .12, 0, "left"), ("Tre Jones", .12, 0, "left"), ("Scottie Barnes", .12, 0, "left"), ("Anthony Black", -.12, 0, "right")]:
    r = e[e.name == nm].iloc[0]
    ax.text(r.x + dx, r.y + dy, nm, ha=ha, va="center", fontsize=9.3, color=INK, fontweight="bold" if nm == "Cooper Flagg" else "normal", zorder=5)
ax.set_xlim(-4.7, 4.1); ax.set_ylim(-7, 6.4)
print("scatter range", e.x.min(), e.x.max(), e.y.min(), e.y.max())
ax.set_xlabel("Change in free throw attempts per 36 minutes"); ax.set_ylabel("Change in potential assists per 36 minutes")
finish(fig, "fig4_growth_scatter.png", f"Year-over-year change, {len(e)} NBA players", "2025/26 to 2026/27. 20+ minutes a game in both seasons, 40+ games last season and 15+ this season.\n" + SRC, top=.9, bottom=.215)

# Fig 5: rolling 10-game rates across both seasons
x = pd.read_csv(D / "flagg_gamelog_bref.csv")
fig, axs = plt.subplots(1, 2, figsize=(8, 3.9))
for ax, k, lab in zip(axs, ["fta", "ast"], ["Free throw attempts per 36 minutes", "Assists per 36 minutes"]):
    for s, c, off in [(R, GREY, 0), (Y, ACC, 70)]:
        z = x[x.season == s]
        r = (z[k].rolling(10).sum() / z["min"].rolling(10).sum() * 36).values
        t = np.arange(len(z)) + 1 + off
        ax.plot(t, r, color=c, lw=2, solid_capstyle="round")
        mean = z[k].sum() / z["min"].sum() * 36
        ax.plot([1 + off, len(z) + off], [mean] * 2, color=INK, lw=1, ls=(0, (4, 3)))
        ax.text(1 + off if s == R else 68.5, mean + .28, f"{mean:.1f}", ha="left" if s == R else "right", fontsize=9.3, color=INK)
    ax.axvline(70.5, color="#B8B8BE", lw=1)
    ax.set_ylim(0, 12.8); ax.set_xlim(0, 97); ax.set_xticks([1, 20, 40, 60, 70, 96], ["1", "20", "40", "60", "", "96"])
    ax.text(35, 11.9, "2025/26", ha="center", fontsize=9.3, color=MUTED); ax.text(83.5, 11.9, "2026/27", ha="center", fontsize=9.3, color=MUTED)
    ax.set_title(lab, loc="left", fontsize=10, color=INK); ax.set_xlabel("Career game"); ax.grid(axis="x", visible=False)
finish(fig, "fig5_timing.png", "The climb started before the summer", "Solid: rolling 10 games within each season. Dashed: season average. Source: Basketball-Reference game logs through 19 Dec 2026.", top=.8, bottom=.24, wspace=.16, left=.06)
