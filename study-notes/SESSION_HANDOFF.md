# Session handoff (read this first in a new session)

## Who and what
- Student preparing for **CS5802 (Brunel): 2 hours, closed book, joint exam for QDA (CS5701) and Modern Data (CS5702)**.
- Section A: ~15 to 18 MCQs, must pass, passing gives at least C-. Section B: one open data-analysis question with sub-questions; graded F to A*; no code writing, no new calculations; explain reasons; state assumptions.
- Exam window per the overview slides: 5 to 23 January (year as in the repo says 2026; the student's sessions are dated Nov 2026, so treat the year as ambiguous and ask).
- The repo contains the course PDFs, labs and data. `CS5802_Jan2025_PracticeExam.pdf` is last year's paper. **The student wants it saved for the END as the timed test, after all topics are studied.** Already "spent" from it: Part A Q1 (t-test), Q14 (mean imputation, answers A and B), and the QB.1/QB.2 `studentsDF` output.
- An unverified item: the student mentioned a "mock tomorrow". The emails in the repo describe an exam "launch" briefing, not a mock. It is unclear whether a mock exists.

## How the student wants to be taught (important)
1. **Explain first**, as if learning for the first time: define terms before using them, go step by step, show how ideas connect.
2. Then give an **exam-ready summary** in exam language.
3. Then **2 to 3 short questions**. Only continue when they get them right.
4. If they get one wrong: ask a guiding question instead of giving the answer; after about two tries, give the answer with the working.
5. Do not skip steps. Explanation quality matters as much as correctness. **Say so when the material is ambiguous instead of guessing.**
6. If a concept confuses them: first give the one sentence that makes the rest make sense, plus an everyday analogy with no technical terms, then 3 questions.
7. They find long, dense replies overwhelming. Keep each lesson tight and use small numbers.
8. They want a lot of recall aids ("what comes for what").

## Files in `study-notes/`
- `CS5802_Study_Notes.md`: detailed notes on all lectures, tagged [SLIDES] / [GENERAL] / [PAPER], plus Section B templates and the facts of the practice paper's output.
- `Lecture9_Logistic_Regression_Notes.md`: detailed Lecture 9 notes.
- `Taught_Topics_1-3.md`: what has been explained so far and the pending Topic 3 questions.

## Course content gaps (not in the repo, so notes are general knowledge only)
- Modern Data Week 5 (data quality, cleaning, imputation), Week 7 (presenting data), Week 9 (sentiment analysis), Week 10 (PCA and autoencoders). The student confirmed these are not yet covered by the course. The repo's "Lecture 7" file is the NLP lecture, though the study guide lists NLP as Week 8; the numbering looks inconsistent.
- Week 10 revision lectures and the Brightspace practice questions are not in the repo.

## Plan and progress
| # | Topic | Status |
|---|---|---|
| 1 | Data and single columns | Done. Quiz 7/10. Misses: left-skew (mean < median), adding a constant (mean + c, SD unchanged), SD vs variance units. Re-taught; student then answered skew questions correctly. |
| 2 | Samples and CIs | Done. Student correctly answered population/sample, wider/narrower, and the inside/outside-CI rule. |
| 3 | Hypothesis tests | Explanation delivered. **Check questions not yet answered.** |
| 4 | Count data (chi-squared, Fisher) | Not started |
| 5 | Correlation, simple regression, residual plots | Started earlier in a faster style; **re-teach properly** (taxi fare: intercept and slope; change in y = slope x change in x; units, mm vs cm in a mouse example; p-value tests slope = 0; R-squared; four diagnostic plots) |
| 6 | Linear models with categories (ANOVA/ANCOVA), ablation | Not started |
| 7 | Multiple regression, model building, data quality, imputation | Not started |
| 8 | Logistic regression, choosing a model | Notes written, not taught step by step |
| 9 | Modern Data: R basics, reproducibility, FAIR, rich data | Not started |
| 10 | NLP and text | Not started |
| 11 | Sentiment analysis and PCA | General knowledge only |
| 12 | Fresh mock, then the Jan 2025 paper timed | Last |
Estimated: about 8 to 9 hours teaching plus about 3 hours for mock and paper.

## Recurring mistakes of this student (watch for these)
- Mixing up **positions (ranks) and values** when computing quartiles.
- Dividing by n instead of n - 1 for SD.
- Adding or taking differences between neighbouring values instead of distances from the mean.
- Saying a claimed value "is the same" when it is inside a CI; correct wording: "cannot rule out / not enough evidence".
- Arithmetic order (3 + 2 x 5 = 13, not 25).
- Confusing "predicted value at x" with "change in prediction when x changes".
- Using a histogram for a categorical variable (it is for continuous numerical variables).

## Notes on repo state
- The original local clone in the first session had a damaged git object store ("bad object HEAD"); changes were pushed from a fresh clone on branch `exam-prep-notes`.
