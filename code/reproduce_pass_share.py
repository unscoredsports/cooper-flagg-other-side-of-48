"""Reproduce the headline result of report.md from the files included in this repository.

Needs only data/flagg_drives_by_game.csv and data/league_drives_by_season.csv.
Run: python code/reproduce_pass_share.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"
ROOKIE, SECOND = "2025-26", "2026-27"
rng = np.random.default_rng(7)

games = pd.read_csv(DATA / "flagg_drives_by_game.csv")
a = games[games.season == ROOKIE].reset_index(drop=True)
b = games[games.season == SECOND].reset_index(drop=True)


def share(x, rows=slice(None)):
    """Passes out of drives divided by drives, on totals."""
    return x.drive_passes.values[rows].sum() / x.drives.values[rows].sum()


# 1. Size of the change, with a bootstrap that resamples whole games
diff = share(b) - share(a)
boot = [share(b, rng.integers(0, len(b), len(b))) - share(a, rng.integers(0, len(a), len(a))) for _ in range(20_000)]
low, high = np.percentile(boot, [2.5, 97.5])

# 2. Permutation test: shuffle the games between the two seasons
hits = 0
for _ in range(20_000):
    q = rng.permutation(len(games))
    hits += abs(share(games, q[:len(b)]) - share(games, q[len(b):])) >= diff

# 3. How often does one fixed pass share produce a gap as wide as Philadelphia -> Chicago?
rate = (b.drive_passes / b.drives).values
chi = int(b.index[b.date_us == "2026-12-19"][0])
gap = abs(rate[chi] - rate[chi - 1])
sim = rng.binomial(b.drives.values, share(b), (200_000, len(b))) / b.drives.values
seasons_with_gap = (np.abs(np.diff(sim, axis=1)).max(1) >= gap - 1e-9).mean()

# 4. Game-by-game checks: without the highest-share game, and games above the rookie average
top = b.drop(index=int(np.argmax(rate)))
above = {name: (int((x.drive_passes / x.drives > share(a)).sum()), len(x)) for name, x in ((ROOKIE, a), (SECOND, b))}

# 5. League context
lg = pd.read_csv(DATA / "league_drives_by_season.csv").set_index("season")
per_game = lg.drives / lg.team_games
lg_share = lg.drive_passes / lg.drives

print(f"Pass share, {ROOKIE}: {share(a):.1%}   {SECOND}: {share(b):.1%}")
print(f"Change: {diff * 100:+.1f} points, 95% interval {low * 100:.1f} to {high * 100:.1f}")
print(f"Shuffles with a difference this large: {hits} of 20,000")
print(f"Philadelphia {rate[chi - 1]:.0%}, Chicago {rate[chi]:.0%}. Simulated seasons with a gap this wide: {seasons_with_gap:.0%}")
print(f"{SECOND} without the game with the highest share: {share(top):.1%}")
for name, (n, total) in above.items():
    print(f"Games above the rookie average, {name}: {n} of {total} ({n / total:.0%})")
print(f"League pass share: {lg_share[ROOKIE]:.1%} to {lg_share[SECOND]:.1%}")
print(f"League drives per team per game: {per_game[ROOKIE]:.1f} to {per_game[SECOND]:.1f} ({per_game[SECOND] / per_game[ROOKIE] - 1:+.0%})")
