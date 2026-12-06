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
- `Topic2_Samples_and_CIs_Detailed_Notes.md`: detailed, updated notes from the Topic 2 redo (lessons 2A-2D done; final re-quiz pending). Update this file as lessons proceed.
- `Topics_1-3_Detailed_Notes.md`: **very detailed notes for Topics 1 to 3**, including all the factors that make a CI wider or narrower (with a worked grid), z vs t and sigma vs s, symbols, mistakes, and both quiz banks with reasons.
- `extracted-text/`: plain text of every lecture/lab PDF (read these instead of the PDFs).
- `Study_Guide_Ordered.md` (+ `CS5802_Study_Guide.docx`, generated from it): **MAIN STUDY DOC**, 21 chapters in learning order: QDA 1-12, R basics 13, Modern Data 14 (engineering, rich data, EDA, presenting data, LLM tools), data quality 15, NLP 16, sentiment 17, PCA 18, exam + Section B top marks 19, practice bank 20, trap bank 21, coverage. No keyword bank (student asked to remove it). Regenerate the docx after every edit: `python3 study-notes/md2docx.py study-notes/Study_Guide_Ordered.md study-notes/CS5802_Study_Guide.docx` (needs python-docx).
- Student's preferred method (Dec 6): NOT slow lessons. Give detailed notes to read; student asks doubts; then quizzes/tests.
- Student's lecturer practice sets (set 1 done 10/10; set 2 Q1-Q3 done, Q4-Q6 in progress, Q7-Q10 left; Week 10 set of 9 left) are being used as the working practice material.

## Course content gaps (not in the repo, so notes are general knowledge only)
- UPDATE Dec 6: student added CS5702_W10_Revision, CS5702_Lect8_Sentiment_Analysis, CS5702_W6_PresentingData, CS5702_W6_ChatGPT (text in extracted-text/). Revision lecture: ~20 MCQs worth 1-4 marks; Section B has 6 sub-questions (quality check, clean, EDA, model, text analysis); PCA is NOT on the revision topic list. Still missing: MD Week 4 EDA, Week 5 data quality, Week 10 PCA, QDA revision guidance.
- (Older notes below.)
- Modern Data Week 5 (data quality, cleaning, imputation), Week 7 (presenting data), Week 9 (sentiment analysis), Week 10 (PCA and autoencoders). The student confirmed these are not yet covered by the course. The repo's "Lecture 7" file is the NLP lecture, though the study guide lists NLP as Week 8; the numbering looks inconsistent.
- Week 10 revision lectures and the Brightspace practice questions are not in the repo.

## Plan and progress
| # | Topic | Status |
|---|---|---|
| 1 | Data and single columns | Done. Quiz 7/10. Misses: left-skew (mean < median), adding a constant (mean + c, SD unchanged), SD vs variance units. Re-taught; student then answered skew questions correctly. |
| 2 | Samples and CIs | **Redo in progress** (see "Topic 2 REDO" below). The first pass went fine but an external quiz showed gaps. |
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

## Topic 2 REDO (in progress): external quiz results
The student took a 10-question external quiz on Topic 2 and scored badly on these (all are about ideas the first Topic 2 lesson did not teach deeply):
- Q1: 54% of a sample of 400 voters is a **statistic** (sample estimate), not a confidence level (chose confidence level).
- Q3 and Q10: **standard error = s/sqrt(n)**, so quadrupling n halves the SE and the margin of error; halving the margin of error needs 4x the sample. (Chose "stays the same" and "divide n by 2".) The first lesson only said "bigger n gives narrower" without the square-root rule.
- Q6: the correct reading of a 95% CI is "about 95% of intervals built this way from repeated samples would contain the true mean". The sample mean is always at the centre of its own CI, so "95% probability the sample mean is inside" is wrong.
- Q7: 90% -> 99% confidence makes the interval **wider** (bigger critical value). They chose narrower.
- Q8: t has heavier tails than z, so it gives **wider** intervals for small samples (extra uncertainty from estimating sigma by s). They chose narrower.
They got right: voluntary-response bias (Q2; general knowledge, not in slides), CLT (Q4; the slides mark it not assessed), CI for n=64, mean 240, s=16 is (236.08, 243.92) (Q5), and "50 outside the CI means evidence against the claim" (Q9).
Planned mini-lessons: 2A statistic vs parameter vs confidence level; 2B standard error and sample size (sqrt rule); 2C what "95%" means; 2D why t, and width (confidence level and n). Each followed by 2 to 3 short questions. Then re-quiz.

## Reading the PDFs
- Extracted text of all lecture/lab PDFs is in `study-notes/extracted-text/` (made with `pypdf`). Read those instead of the PDFs.
- If you need to extract again in a sandbox with no write access: `python3 -m pip install --target /tmp/pylib pypdf` then `PYTHONPATH=/tmp/pylib python3 -c "..."`. Page images (for plots in the practice paper): `pip install --target /tmp/pylib pymupdf` and render pages with `import pymupdf`.
- The practice paper's R output and plots are images, so the text file misses them. Use the page images, or the facts listed in section 10 of `CS5802_Study_Notes.md`.

## Notes on repo state
- The original local clone in the first session had a damaged git object store ("bad object HEAD"); changes were pushed from a fresh clone on branch `exam-prep-notes`.
