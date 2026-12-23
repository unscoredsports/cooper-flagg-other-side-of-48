# Data

## Included

| File | Contents | Source |
|---|---|---|
| `flagg_drives_by_game.csv` | Cooper Flagg's drives, and what followed them, in 96 games | NBA.com tracking |
| `league_drives_by_season.csv` | League totals for drives, five seasons | NBA.com tracking |
| `league_drives_by_month.csv` | The same totals by month, from 2024/25 | NBA.com tracking |
| `article_results.json` | Results quoted in the report | Our calculations |
| `scoring_decomposition.json` | Where the added points came from | Our calculations |

`team_games` counts each game twice, once per team.

## Not included

These tables hold statistics for hundreds of players or full game logs. They belong to the original providers, so this repository links to the source instead of copying them.

| File expected by the code | Contents | Where it came from |
|---|---|---|
| `flagg_gamelog_bref.csv` | One row per game: `season, date, loc, opp, result, min, fg, fga, fg3, fg3a, ft, fta, trb, ast, stl, blk, tov, pts` | Basketball-Reference game logs |
| `league_players_2026-27_tracking.csv` | Totals for 270 players in 2026/27, with their 2025/26 totals in the `prev_` columns | NBA.com: drives, passing, possessions, hustle, player totals |
| `league_drive_passes_2025-26.csv` | `id, prev_drives, prev_drive_passes` for 232 players | NBA.com drives, 2025/26 |

NBA statistics are used here for non-commercial analysis, with attribution to NBA.com. Anyone reusing them should read the [NBA.com terms of use](https://www.nba.com/termsofuse).
