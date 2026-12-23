# The Other Side of 48

**What changed in Cooper Flagg's second NBA season, and what did not.**

On 17 December 2026 Cooper Flagg scored 19 points in Philadelphia. Two days later he scored 48 against Chicago. NBA.com recorded the same number of drives in both games: **23**.

This study asks what separates those two nights, and whether it explains his jump from 21.0 to 26.6 points per game.

**[Read the report (PDF)](report.pdf)** · [Read it on GitHub](report.md)

![Share of Flagg's drives that ended in a pass, game by game](figures/fig1_pass_share_by_game.png)

## What we found

- **He passes out of drives far more often.** The share rose from 33.6% to 45.4% (+11.8 percentage points, 95% interval 5.9 to 17.6). The league average barely moved.
- **The two games are extremes of one season.** A player with one fixed pass share would still produce a swing that large between consecutive games in about 27% of seasons.
- **Most of his new points and free throws come from outside his drives.**
- **"He drives as much as before" is not a safe claim.** His recorded drives are flat, but the league's count fell by 19%.

![Change in free throw attempts and potential assists for 159 players](figures/fig4_growth_scatter.png)

## How we checked it

- **Bootstrap** of whole games, to measure the uncertainty of the change
- **Permutation test** across his 96 career games
- **Simulation** of 200,000 seasons with a fixed pass share, to see how much chance alone can do
- **League comparison** with 158 other players, under six eligibility rules

The sample is small: 26 games this season. The report lists this and the other [limitations](report.md#6-limitations).

## Run it yourself

You need Python 3.

```bash
pip install -r requirements.txt
python code/reproduce_pass_share.py
```

This recomputes the pass share result from the data in this repository. The other scripts show how the rest was calculated, but they need player-level tables that we do not redistribute. See [data/README.md](data/README.md).

## What is in here

| | |
|---|---|
| `report.pdf`, `report.md` | The full study |
| `figures/` | The five charts |
| `code/` | The analysis, in Python |
| `data/` | Included data, results, and notes on what is left out |
| `SOURCES.md` | Sources with links |

## About

Written by **Alessandro Caravani** for **Unscored**, which tells sports stories through data. *The score is half the story.*
Instagram: [@unscoredsports](https://www.instagram.com/unscoredsports/)

Data through 19 December 2026. Sources: NBA.com and Basketball-Reference. This is an independent, non-commercial project, not affiliated with the NBA, the Dallas Mavericks or Cooper Flagg. Topic, editorial direction and final decisions by Alessandro Caravani, who also carried out the game-by-game checks in section 4.1 of the report. Research, code and drafting were done with AI assistance (Claude). The main result can be reproduced from the data and code in this repository.

© 2026 Alessandro Caravani · Unscored. You are welcome to quote the findings with credit and a link.
