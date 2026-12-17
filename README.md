# NBA Workload and Next-Game Shooting Efficiency

Does playing more minutes than usual precede lower shooting efficiency in an NBA player's next appearance, especially on consecutive nights?

A group sports analytics case study by **Ryan Yu, Carmel Tong, and Carter Hooper**.

[Project page](https://ryanyu808.github.io/nba-workload-shooting-efficiency/) · [Report](docs/downloads/NBA_Workload_Report.pdf) · [Slides](docs/downloads/NBA_Workload_Deck.pdf) · [Executed notebook](analysis.ipynb)

![Cover of the NBA workload case study, with a basketball hoop and an editorial title](docs/assets/cover.png)

## Main finding

Across **123,045 eligible appearance pairs from 872 players**, the primary multiple linear regression found no clear decline in next-appearance true shooting percentage after above-normal playing time.

| Adjusted comparison | Estimate | 95% confidence interval | p value |
|---|---:|---:|---:|
| Ten extra minutes above the player's earlier average | +0.07 TS percentage points | −0.31 to +0.46 | 0.706 |
| Additional slope on consecutive nights compared with appearances with rest | −0.19 TS percentage points | −1.14 to +0.75 | 0.687 |

The sample covers **2016–17 through 2025–26**, excluding 2019–20 and 2020–21 in the primary analysis. The confidence intervals include zero. All nine saved sensitivity specifications also have intervals spanning zero.

![Adjusted above-normal workload associations with 95 percent confidence intervals by rest group](docs/assets/recovery-slopes.png)

For coaching and performance staff, the estimates support using minutes deviations as context in an individual review. They provide limited evidence for an automatic next-appearance shooting adjustment based on minutes alone. The analysis describes associations conditional on an eligible recorded return and shooting outcome.

## Study design

* **Player-specific workload.** Usual minutes are the mean of valid earlier appearances in the same season, excluding the exposure game. A 38-minute game after a 28-minute earlier average represents ten extra minutes.
* **Ordered outcomes.** Each row pairs an exposure appearance with the next recorded appearance in the same season and team. Consecutive calendar dates mean zero full rest days.
* **Rotation-player sample.** At least ten earlier valid appearances, an earlier average of at least 15 minutes, valid shooting data, and zero to six full rest days.
* **Multiple linear regression.** Separate terms for above-normal and below-normal minutes, with usual minutes, exposure-game TS%, rest, age, home/away, and season controls. Confidence intervals cluster by player. An interaction model compares slopes by rest.
* **Predictive comparison.** A regression tree and predictive MLR train on earlier seasons and evaluate later appearances. Their RMSE is about 22.50 TS percentage points, compared with 22.42 for historical player shooting. The tree's selected maximum depth is four, with at least 200 observations per leaf.

Version 2 followed exploration of version 1 and reused its later evaluation seasons. Treat the association estimates and forecasting comparison as **exploratory**. The report explains coaching selection, missing source games, small shooting samples, and selection into an observed return.

## Explore the work

| Resource | Contents |
|---|---|
| [analysis.ipynb](analysis.ipynb) | Executed workflow from raw game logs to estimates, diagnostics, sensitivity checks, and figures |
| [Industry report](docs/downloads/NBA_Workload_Report.pdf) | Full question, related work, data, methods, findings, interpretation, and recommendations |
| [Eight-slide deck](docs/downloads/NBA_Workload_Deck.pdf) | A concise visual case study for portfolio readers |
| [Editable presentation](docs/downloads/NBA_Workload_Deck.pptx) | PowerPoint with native charts, a table, source notes, and presenter cues |
| [Editable report](docs/downloads/NBA_Workload_Report.docx) | Word edition of the industry report |
| [Results](results/) | Saved model tables, sample flow, source coverage, figures, and analysis manifest |
| [Data sources](DATA_SOURCES.md) | Download instructions, provenance, and the analyzed input hashes |
| [Data dictionary](DATA_DICTIONARY.md) | Row definition, units, and timing of the master dataset variables |

## Reproduce

Use Python 3.11 or later. Clone this repository, then run these commands from its root.

```bash
git clone https://github.com/ryanyu808/nba-workload-shooting-efficiency.git
cd nba-workload-shooting-efficiency
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS or Linux
# source .venv/bin/activate
python -m pip install -r requirements.txt
```

Download `PlayerStatisticsExtended.csv` and `Players.csv` into `data/raw/`, following [DATA_SOURCES.md](DATA_SOURCES.md). Check that they match the study inputs.

```bash
python scripts/check_data.py
jupyter notebook analysis.ipynb
```

Restart the notebook kernel and run all cells in order. The notebook writes outputs to `results/`, including the compressed master dataset. Set the `NBA_DATA_DIR` environment variable to point to another folder containing both inputs. Re-running with an updated source release can change the results. The saved manifest records the original execution environment.

## Credits and project origin

**Group members** — Ryan Yu, Carmel Tong, and Carter Hooper.

The project began in USC DSO 478 in November 2026. This portfolio edition was prepared in December 2026. It presents the executed version 2 study with portable paths and materials for public readers.

OpenAI Codex assisted with data preparation, code, execution, literature checking, analytical writing, and portfolio preparation. The notebook documents development corrections and the exploratory revision.

**Data** — Eoin A. Moore's [NBA Dataset: Box Scores and Stats](https://www.kaggle.com/datasets/eoinamoore/historical-nba-data-and-player-box-scores). The provider credits NBA.com. Obtain original data from that provider. This repository distributes study code, aggregate outputs, and project materials.

**Cover photograph** — Malte Sohns, [Unsplash](https://unsplash.com/photos/close-up-of-a-basketball-hoop-and-net-_RprfmBAP3Q). The image illustrates basketball and does not document an analyzed NBA event.

Full research references appear in the report and notebook.
