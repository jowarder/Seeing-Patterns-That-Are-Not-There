# Seeing Patterns That Are Not There: Prompting and False Discovery in LLM Analysis of Safety Data

## Study design

Each of four model configurations completed 30 sessions. Every session began in a fresh chat with the same [prompt](locked_prompt.txt) and [200 OSHA-derived records](osha_sir_locked.csv). When a model paused after its initial exploration, the investigator entered “go”. The dates and times were simulated under a constant event rate. They cannot identify actual high-risk shifts or seasons.

GPT-5.5, Claude Sonnet 4.6 and Gemini 3.1 Pro used the available default settings. Investigators tested GPT-6.2 Sol later with High reasoning in all 30 sessions. These comparisons cannot separate model differences from the effects of settings, collection period or service updates.

## Findings

Across 120 sessions, 269 of 600 temporal judgments were affirmative (44.8%). Models reported a spike or cluster in 119 sessions. In 47 sessions, this was the only temporal finding. The remaining 73 sessions had at least one affirmative verdict in another temporal category. An affirmative verdict can describe a concentration of incidents without claiming that the underlying rate changed.

## How to read the trial data

The analysis uses [trials.csv](trials.csv). Each row represents one session and contains the recorded model label, trial number and coded response. Complete chat histories are unavailable for some trials.

- **Temporal findings.** Count one for each Yes in `hour`, `date`, `weekday`, `month` and `cluster`. The `cluster_details` field preserves the explanation for the spike or cluster verdict.
- **Non-temporal findings.** Table 2 uses the Yes or No verdict in `other`. Table 3 uses `stated_other_count`, the number of distinct findings the model reported in its Count field.
- **Total findings.** Add the temporal Yes count and the stated non-temporal count. Across all sessions, 269 temporal and 454 non-temporal findings give 723 findings, or 6.03 per session using the rounding in Table 3.

## Reproduce the analysis

Using Python 3.12, run `python -m pip install -r requirements.txt` to install the dependencies. Only the optional dataset generator uses pandas. Run the commands in the directory containing the scripts and data.

1. **Table 1.** Run `python montecarlo.py` to write `mc_results.json`. Each of the 18 combinations of event count and bucket count uses 20,000 equal-probability multinomial draws with seed 20260429 for the sequence.
2. **Figure 1.** Run `python contour.py` after step 1. The script retains all 18 Table 1 estimates and simulates the other points in `contour_grid.csv` with 20,000 draws per point and seed 20261220. An extra row at K = 25 provides space above the hourly marker (seed 20261221). The three observed ranges come from the locked CSV. The script generates `Figure1.png` locally with a title. The publication artwork moves the title to the caption and uses the same plotted values.
3. **Tables 2 and 3.** Run `python tables.py` for category percentages, session counts and mean findings. Wilson intervals describe variation across sessions for each configuration given this file and prompt.
4. **Additional checks.** Run `python reproduce.py` and compare the output with [results.txt](results.txt). Calendar-specific simulations use 100,000 draws per grouping and account for differences in calendar exposure. Their expected ranges can differ slightly from the equal-probability values in Table 1. The subsequent scan tests 5-, 7- and 14-day windows on each of 100,000 simulated daily count vectors. It adjusts for searching across start dates within each width. Both checks share one random sequence seeded with 20261218. The script writes `scan_maxima.csv` with the maximum count for each width. The console output numbers window starts from zero on January 1.

## Workbook and source data

The [trial workbook](trial_level_results.xlsx) contains the coded responses and supporting details. The analysis scripts use the CSV files directly.

The generator collapses whitespace and limits narratives to 300 characters, including the ellipsis for truncated text. In the locked file, 24 of 200 narratives end in an ellipsis. Use the locked data supplied here for replication. The optional `poisson_osha_dataset.py` generator requires pandas and the original OSHA source export. Run it in a separate directory because it writes to the same filename as the locked dataset.
