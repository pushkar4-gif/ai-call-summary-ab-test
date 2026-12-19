# AI Call Summary Feature: Roadmap and A/B Experiment

An independent portfolio project by an MS Data Science and Management student (IIM Amritsar and IIT Ropar), applying product-management and analytics skills. A product case study: define, prioritise and test an AI call-summary feature for a voice-AI support platform. It covers the PRD, metrics, RICE prioritisation, a Jira-ready backlog, wireframes, experiment design, and a Python analysis of a **simulated** A/B test ending in a ship/no-ship recommendation.

> **Data disclaimer:** the experiment data is **simulated** (`src/simulate_data.py`, seed 42). The product is hypothetical. The 11% effect size and other parameters are my assumptions, so results demonstrate the method, not real-world performance.

## Problem
Support agents lose time on after-call notes. Can an AI summary cut after-call work (ACW) time without hurting quality?

## What is in this repo
| Path | What it shows |
|---|---|
| `docs/PRD.md` | Problem, personas, goals and non-goals, metrics, risks, rollout |
| `docs/rice_prioritization.csv` | 8 candidate features scored with RICE |
| `docs/jira_backlog.csv` | User stories with acceptance criteria and story points (Jira CSV-import format) |
| `docs/wireframes.md` | Low-fidelity screens |
| `docs/experiment_design.md` | Hypothesis, randomisation, metrics, sample-size table |
| `src/power_analysis.py` | Sample-size and power calculation |
| `src/simulate_data.py` | Generates 600 simulated agents (300 per arm) |
| `src/analyze_experiment.py` | Primary test, guardrail, segment cut, SRM check, chart |
| `results/` | `results.json` and `experiment_summary.png` |

## Run it (works on Windows, Mac, Linux)
Requires Python 3.9 or newer.
```bash
# 1. Open a terminal inside the project folder (the one containing run_all.py)
# 2. Install the libraries
pip install -r requirements.txt
# 3. Run everything with one command
python run_all.py
```
This prints the sample-size table and the experiment results, regenerates `data/simulated_experiment.csv`, and writes `results/results.json` and `results/experiment_summary.png`. The scripts can be run from any folder.

**Troubleshooting**
- `python` not found: try `python3 run_all.py` (Mac/Linux) or `py run_all.py` (Windows).
- `pip` not found: use `python -m pip install -r requirements.txt`.
- `ModuleNotFoundError`: the install in step 2 did not finish; run it again.

## Results (simulated)
| Metric | Control | Treatment | Difference |
|---|---|---|---|
| Avg ACW (seconds) | 295.0 | 267.7 | **-27.3s (-9.3%)**, 95% CI [-44.9, -9.7], p = 0.0024 |
| QA score | | | -0.19 points, 95% CI [-1.43, 1.05] |

- Sample ratio check passed (300 / 300).
- Treatment edit rate averaged 34%, so about two thirds of summaries were saved unchanged.
- By experience tier (Bonferroni-adjusted): **new agents -17.5%** (p = 0.0004); mid -3.3% and senior -7.5%, neither significant.

![Experiment summary](results/experiment_summary.png)

## Recommendation: staged ship, not full launch
1. **Ship to new-agent tier first.** The effect is large and statistically solid there.
2. **Keep mid and senior agents in the experiment.** The overall result is significant, but the segment evidence is weak and the observed -9.3% is just under the 10% target.
3. **Do not treat the QA guardrail as proven.** The lower CI bound (-1.43) is barely inside the -1.5 margin, and the test was underpowered for it (about 447 agents per arm needed, 300 used). Extend the test or monitor QA closely during rollout.
4. **Gate launch on PII redaction (CS-8)** and track edit rate and thumbs-down as early quality signals.

## What I would do next
- Per-call-category analysis of QA score and repeat contact rate.
- Novelty-effect check: does the ACW gain persist after week 2?
- Test a mixed Hindi/English summary variant (v2 candidate in RICE).

## Author
Pushkar Narnaware, MS Data Science and Management student, IIM Amritsar and IIT Ropar (2025 to 2027). [LinkedIn](https://www.linkedin.com/in/pushkar-narnaware/)
