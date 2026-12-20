# Seeing Patterns That Are Not There: Prompting and False Discovery in LLM Analysis of Safety Data

Four model configurations each completed 30 sessions with the same file and prompt. Across 120 sessions, 269 of 600 temporal verdicts were affirmative. Of the 120 sessions, 47 identified only a spike or cluster and 73 also identified at least one other temporal pattern. A busy interval can occur by chance. An affirmative verdict alone does not establish that a model inferred a change in risk.

The [trial workbook](trial_level_results.xlsx) contains the coded responses. The analysis uses [trials.csv](trials.csv). For Claude trial 30 the stated count is 4 (P62) and the item tally is 5 (Q62). The [earlier three-model files](https://github.com/jowarder/Seeing-Patterns-That-Are-Not-There/tree/9f1a51d163b249880f0028534a863d29f0458275) remain in the commit history. Collection period and reasoning setting limit comparisons with the fourth configuration.

Use the locked CSV for replication. The optional historical generator poisson_osha_dataset.py requires pandas and the original source export. Run it in a separate directory because it overwrites the experimental CSV.

## Reproduction

The file osha_sir_locked.csv contains 200 public OSHA-derived records with synthetic dates and times. The dates are unsuitable for estimating actual workplace risk. The original prompt is in locked_prompt.txt. Investigators used “go” when a model paused.

Use Python 3 with NumPy 2.3.5. Matplotlib and Pillow are needed only for the contour graphic. Run these commands from the repository root.

1. Run python montecarlo.py to reproduce Table 1. The original seed is 20260429. Each of 18 cells uses 20,000 equal-probability multinomial draws. The script writes mc_results.json. The approximate values in its final column illustrate Equation (2).
2. Run python contour.py to regenerate Figure 1. The original contour grid was unavailable. The reconstruction preserves the 18 original estimates, fills the remaining grid with 20,000 draws per point using seed 20261220, and interpolates between points. The three observed labels use the relative ranges in results.txt. The CSV grid and image are included. The colored margin above K = 24 uses an extra K = 25 simulation row with seed 20261221. The three experimental points are unchanged.
3. Run python reproduce.py for the four-model verdict counts, observed bucket ranges, calendar-specific check and retrospective window search. Compare console output with results.txt. The calendar and window simulations use seed 20261218 in a single sequence. Each calendar grouping uses 100,000 draws. The subsequent scan uses 100,000 daily count vectors, evaluating all three widths on each. scan_maxima.csv is generated on demand. Window starts count from zero on January 1. These comparisons account for selection of dates within a width only.
4. Run python tables.py for Tables 2 and 3. Wilson limits describe session-level variability conditional on the file and prompt. Only model-specific intervals are computed.

Each row of trials.csv identifies a recorded model and trial number. Columns hour, date, weekday, month and cluster represent the five temporal verdicts. The other column is the non-temporal verdict. stated_other_count uses the number in the model’s Count field. The final column preserves the cluster explanation with outer whitespace removed. Trial details are structured records, not complete chat histories.

The first period comprised GPT-5.5, Claude Sonnet 4.6 and Gemini 3.1 Pro. GPT-6.2 Sol used High reasoning in the second. A Yes may describe an observed concentration without asserting that the underlying rate changed. The simulations provide reference distributions for the counts. They do not represent additional model sessions.
