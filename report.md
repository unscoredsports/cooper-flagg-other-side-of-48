# The Other Side of 48

**What changed in Cooper Flagg's second NBA season, and what did not**

Alessandro Caravani · Unscored · December 2026 · Data through 19 December 2026

---

## Abstract

On 19 December 2026 Cooper Flagg scored 48 points against Chicago in his last game as a teenager. Two days earlier, in Philadelphia, he had scored 19. NBA.com tracking recorded the same number of drives in both games: 23.

This study asks what separates those two nights, and whether the answer also explains his second-year jump from 21.0 to 26.6 points per game. It combines Basketball-Reference game logs, NBA.com tracking data for all 96 of his career games, and a comparison with 158 other players.

- **He passes out of drives far more often.** The share rose from 33.6% to 45.4% of drives (+11.8 percentage points, 95% interval 5.9 to 17.6). The league average barely moved.
- **Philadelphia and Chicago are two extremes of one habit.** They rank second-highest and lowest of his 26 games for pass share. A player with one fixed pass share would produce a swing that large between consecutive games in about 27% of seasons.
- **Most of his new points and free throws do not come from drives.** This holds as recorded and after a correction for a change in the league's drive count.
- **"He drives as much as before" is not a safe claim.** His recorded drives are flat, but the league's fell 19%. Measured against the league, he may be driving considerably more.

No player among the 159 compared has added more potential assists per 36 minutes. In added free throw attempts he is level with Stephen Curry and Egor Dëmin at the top.

---

## 1. Context and question

The 48-point game was covered as a record. Flagg finished his teenage years with four of the five games of 45 or more points ever played by a teenager, and with 20 games of 30 or more points, level with LeBron James.

The box scores of that week suggest a different subject.

| | Philadelphia, 17 Dec | Chicago, 19 Dec |
|---|---|---|
| Result | Lost 108–111 | Won 128–107 |
| Points / rebounds / assists | 19 / 13 / 13 | 48 / 7 / 8 |
| Turnovers | 10 | 4 |
| **Drives** | **23** | **23** |
| Points on drives | 4 | 28 |
| Passes out of drives | 15 | 5 |

The gap on drives accounts for 24 of the 29 points between the two totals. Flagg reached the same starting point 23 times each night, and mostly gave the ball up in one game and kept it in the other.

**Research question.** Is Flagg's second-year leap a change in how often he attacks, in what he does once he attacks, or in something that happens elsewhere?

Two games can raise that question, but they cannot answer it. The rest of the study uses the full record.

## 2. Data

| Input | Coverage | Source |
|---|---|---|
| Game logs | 70 games in 2025/26, 26 in 2026/27 | Basketball-Reference |
| Drives, passes, points, free throws and assists on drives, game by game | the same 96 games | NBA.com tracking |
| League drives, by team and by month | five seasons, 2022/23 to 2026/27 | NBA.com tracking |
| Player totals for both seasons | 270 players, 159 eligible for the comparison | NBA.com |
| Play types and fouls drawn | Flagg, both seasons | NBA.com (Synergy), Basketball-Reference |

NBA.com describes a drive as a player attacking the basket off the dribble in the halfcourt offense. It leaves out plays that start close to the basket, catches on the move, and attacks cut off at once on the perimeter. Cameras and automatic classification produce the count.

The game-by-game drive file sums exactly to the season totals published for Flagg: 1,201 drives and 404 passes in 2025/26, 469 and 213 in 2026/27.

## 3. Method

**Pass share.** Passes out of drives divided by drives, computed on season totals rather than as an average of game percentages.

**Uncertainty.** Drives within a game are not independent, so the game is the unit. The interval comes from 20,000 bootstrap resamples of whole games. A permutation test shuffles the 96 games between the two seasons 20,000 times and counts how often a difference as large as the real one appears.

**The fixed-habit model.** To judge the two December games, I simulate 200,000 seasons in which Flagg passes on every drive with the same probability, 45.4%, and has his real number of drives in each game. This shows how much variation chance alone creates, without any change of approach.

**League comparison.** The 159 players averaged at least 20 minutes in both seasons, with at least 40 games last season and 15 this season. Changes are per 36 minutes. Section 4.4 tests other thresholds.

**League adjustment.** Section 4.2 shows that the league's recorded drives dropped sharply between the two seasons. Where that matters, I report two values: the recorded one, and one that multiplies this season's drive numbers by 1.23, the ratio that would bring the league back to its 2025/26 level.

All random steps use seed 7.

## 4. Results

### 4.1 The two games are extremes of the same season

![Figure 1](figures/fig1_pass_share_by_game.png)

*Figure 1. Passes out of drives as a share of drives, for each game of 2026/27.*

In Philadelphia Flagg passed on 65% of his drives, his second-highest share of the season. Against Chicago he passed on 22%, his lowest.

The swing looks like a change of mind, but the model does not require one. With a fixed 45.4% pass share, a gap this wide between two specific games is rare (0.4%). Over a season with 25 pairs of consecutive games, at least one such gap appears **27%** of the time. The spread across all 26 games is also about what a fixed share would produce: a standard deviation of 12.5 points, against 12.1 in the simulation.

The two games are a good illustration of his range. They are not evidence that he changed approach in 48 hours.

What did change is the average around which those games move. Flagg passed on 33.6% of drives as a rookie and passes on **45.4%** now. In 20,000 random shuffles of his games, no difference that large appeared. At his rookie rate, this season's 469 drives would have produced about 158 passes. He has made 213, roughly two more per game.

The change does not rest on one unusual night. Without the game with his highest pass share (13 passes on 19 drives, on 10 December), the figure is still 44.4%. It is also spread over most of his games. He has gone above his rookie average of 33.6% in 19 of 26 games this season (73%), against 32 of 70 last season (46%).

This is not a league trend. The NBA-wide pass share went from 43.9% to 44.4%. As a rookie Flagg passed out of drives much less than the average player, and he is now slightly above it. Among 39 players with at least 12 drives a game last season, his increase is the largest. With a cut-off of 10 drives he is third of 55, and with 8 he is fourth of 69.

### 4.2 His drives are flat, and that is misleading

Flagg averaged 17.2 drives per game as a rookie and 18.0 this season. Per 36 minutes the two seasons are almost identical, 18.4 and 18.6. The natural reading is that he attacks as often as before.

![Figure 2](figures/fig2_league_drives.png)

*Figure 2. The league's recorded drives over five seasons, and the change for each of 159 players.*

The league says otherwise. Recorded drives per team fell from 66.4 to 54.0 per game, a drop of 19%. Of the 159 players, 84% are down, with a median decline of 21%.

The pattern looks more like a change in measurement than in basketball. The count jumped by 45% between 2023/24 and 2024/25, held between 65.6 and 66.9 in every month of 2025/26, and then dropped at the start of this season. I found no public note from the NBA that explains it, so this remains an inference.

The consequence is a range instead of a number:

- **As recorded**, Flagg's drives per game are up 5%.
- **Relative to the league**, they are up 29%.

If the count became stricter, the second figure is closer to the truth. If teams really are driving less, he has held steady while others stopped. In either case, "he drives no more than last year" is a statement about the counter as much as about the player.

Measures that do not depend on the drive count point to a modest increase. His points in the paint went from 11.3 to 12.1 per game, while the league average per team fell by 6%. The share of his shots taken within three feet rose from 21.8% to 23.6%.

### 4.3 Most of the new points and free throws come from elsewhere

![Figure 3](figures/fig3_on_off_drives.png)

*Figure 3. Flagg's production on drives and in all other situations, per game.*

As recorded, Flagg scores slightly less on drives than he did as a rookie: 10.5 points per game, down from 11.1. Everything else went from 10.0 to 16.2. Free throw attempts outside drives more than doubled, from 2.3 to 5.1.

Some of that shift could be reclassification, if actions once counted as drives no longer are. The league-adjusted column tests this.

| Growth per game | Total | Share from drives, as recorded | Share from drives, league-adjusted |
|---|---|---|---|
| Points | +5.6 | none (−0.6) | 32% |
| Free throw attempts | +3.3 | 17% | 39% |
| Assists | +3.2 | 34% | 51% |

Under both readings, most of the added points and free throws come from outside his drives. For assists, the drive accounts for between a third and a half.

The points themselves split as follows: 57% of the increase came at the free throw line, 25% from threes and 18% from twos. Free throws did most of the work through volume. More attempts were worth 2.7 points per game and better accuracy (82.7% to 87.8%) another 0.4.

Play-type data shows where some of the whistles come from. The share of possessions that ended at the line rose from 13.7% to 23.4% in isolation, and from 8.9% to 16.2% as the ball handler in the pick-and-roll.

### 4.4 How unusual is the leap?

![Figure 4](figures/fig4_growth_scatter.png)

*Figure 4. Change in free throw attempts and in potential assists for 159 players.*

A potential assist is a pass to a teammate who shoots within one dribble, whether or not the shot goes in. Per 36 minutes, Flagg has added 5.4 of them, the most of any player in the group. Ausar Thompson follows at 4.6.

He has also added 3.18 free throw attempts per 36 minutes. Curry is at 3.17 and Dëmin at 3.15. Those differences are far below what 26 games can resolve, so the three are tied.

The rarer fact is the combination. Only one other player, Tre Jones, is in the top five of both lists. Both of Flagg's ranks hold under five alternative eligibility rules, with groups from 88 to 208 players.

### 4.5 The climb began before this season

![Figure 5](figures/fig5_timing.png)

*Figure 5. Rolling 10-game rates across Flagg's 96 career games.*

A season-to-season comparison suggests a jump over the summer. The game logs show an earlier start. In his last 26 rookie games Flagg already averaged 6.4 free throw attempts and 5.7 assists per 36 minutes, up from 4.6 and 4.4 in the first 44.

Measured against that final stretch, this season's gains are still large: 8.4 attempts and 7.9 assists. But by April he had already covered 47% of the distance from his first 44 games to today in free throw attempts, and 38% in assists.

His pass share on drives tells a different story. It was 35.6% in the first half of his rookie year and 32.0% in the second, then 45.1% and 45.7% in the two halves of this season. The passing out of drives is the part that is new.

### 4.6 What it costs

More decisions bring more mistakes. Turnovers rose from 2.3 to 3.5 per game, and there were 10 in Philadelphia. Assists grew faster, so his assist-to-turnover ratio improved from 1.96 to 2.20.

The exception is the pick-and-roll. As the ball handler he now loses the ball on 18.3% of possessions, against 10.5% last season. The data does not say why.

## 5. Discussion

The question offered three options: how often he attacks, what he does next, or something elsewhere. The evidence supports the second and the third.

**What he does next has changed.** The rise in pass share is large, stable within the season, absent from the league as a whole, and unlikely to be chance.

**The scoring leap is broader than the drive.** Free throws are the biggest single piece, and most of the added attempts came outside drives under either reading of the data.

**How often he attacks is unresolved.** The answer depends on whether the league's drop in drives is real.

This is also a correction of the study's own starting point. The first version of the analysis read flat drives as proof of flat aggression. Checking the league totals showed that the measuring stick had moved.

## 6. Limitations

1. **Small sample.** The current season is 26 games. The interval for added free throw attempts per 36 minutes runs from 1.6 to 4.8.
2. **Unknown cause of the league's drop in drives.** The adjustment assumes that any change in counting affected every player and every kind of drive equally. That cannot be checked with public data.
3. **Pass share could be affected too.** If the count now leaves out a particular type of drive, Flagg's share may have moved for that reason. There is a precedent: in 2024/25, when recorded drives per team jumped by 45%, the league's pass share also rose, from 37.7% to 48.1%. Between the last two seasons the league average was stable, which makes a general distortion less likely without excluding one that affects Flagg in particular.
4. **Selected examples.** Philadelphia and Chicago were chosen because they are striking. Section 4.1 accounts for that selection only within this season.
5. **No causes.** Teammates, coaching and defensive coverages also changed between seasons. The data describes what Flagg does, not why.
6. **A flexible season comparison.** The permutation test treats games as interchangeable. A player's form drifts over time, so the true uncertainty is somewhat larger.

## 7. From analysis to content

The project was built for **Unscored**, a sports-data page whose motto is "The score is half the story". A short vertical video based on the same data was published in December 2026.

- **Choice of hook.** The teenage scoring records were already everywhere. "23 drives, 23 drives" needs no explanation and leads straight to the question.
- **An idea that was dropped.** An early angle was that Flagg ranked in the NBA's top 10 for both drives and deflections. It is true per game but disappears per 36 minutes, because it partly reflects his playing time.
- **A claim that was softened.** Flagg is nominally first in added free throw attempts, by about 0.01 over Curry. The article calls it a tie.

Topic, editorial direction and final decisions by Alessandro Caravani, who also carried out the game-by-game checks in section 4.1. Research, code and drafting were done with AI assistance (Claude). The main result can be reproduced from the data and code in this repository.

## 8. Reproducibility

The headline result can be reproduced from the files in this repository:

```bash
pip install -r requirements.txt
python code/reproduce_pass_share.py
```

It recomputes the pass share, its interval, the permutation test, the fixed-habit model and the league averages. Seed 7 makes the output deterministic.

The other scripts in `code/` produced the scoring breakdown, the league rankings and the figures. They need player-level tables from NBA.com and Basketball-Reference that are not redistributed here. `data/README.md` lists each table, its columns and where it came from.

## References

The full list, with links and access dates, is in `SOURCES.md`. The main sources are NBA.com (tracking, play types, player totals), Basketball-Reference (game logs, shooting, advanced statistics) and Associated Press reports on the games of 17 and 19 December 2026.
