# Scenario guide: "what do I do when...?" (detailed, read-and-revise notes)

Tags: [SLIDES] = in your lecture slides. [GENERAL] = general knowledge, not in the slides. [COURSE QUIZ] = pattern seen in the lecturer's practice questions.
Built from `CS5802_Study_Notes.md`, `Topic2_Samples_and_CIs_Detailed_Notes.md` and the lecture text. Covers Topics 1 to 8 (up to logistic regression). Modern Data and NLP are not included yet.

How to use: for any question, (1) name the variable types, (2) name what is being asked (describe / estimate / test / model), (3) look up the scenario below, (4) write the answer with a "because".

---------------------------------------------------------------------

## PART 1. Variable types decide almost everything

| Type | Meaning | Test it with | Examples |
|---|---|---|---|
| Categorical, nominal | labels, no order | "does (a + b)/2 mean anything?" No. | eye colour, drink, course, Species |
| Categorical, ordinal | labels with an order | same test: no | satisfaction scale |
| Categorical, binary | 2 labels | same test: no | paid/defaulted, upgraded yes/no |
| Numerical, discrete | counts | averaging makes sense | cups of coffee per day |
| Numerical, continuous | any value in a range | averaging makes sense | weight in grams, height, study hours |

Traps: categories stored as numbers (group 1/2, region 1/2/3), and ID columns. A mean of them is meaningless. In R, `str()` shows `Factor` for categories and `num` for numbers.

### 1.1 Which plot and which summary?

| What you have | Plot | Summary |
|---|---|---|
| One categorical variable | bar chart (pie chart is also acceptable for categories) | frequency table, relative frequency (proportion), cumulative frequency |
| One continuous variable | histogram, boxplot | location: mean, median. Spread: SD, IQR, range |
| Numerical variable split by a category (hours by course) | side-by-side boxplots, or one histogram per group | mean/median per group |
| Two numerical variables | scatter plot | correlation r |
| Two categorical variables | a table of counts (contingency table), or grouped/stacked bar chart | counts, proportions |

- NEVER a pie chart or bar chart for a continuous variable. NEVER a histogram for a categorical variable. NEVER a mean, SD, variance, median or boxplot for a categorical variable.
- A scatter plot needs two NUMERICAL variables. "Scatter plot of Species (a category) and sepal length" is wrong.
- Location (centre): mean, median, mode. Spread: range, IQR, SD, variance. SD and IQR are NOT measures of location. [COURSE QUIZ: diamond weights]
- Mean vs median: right-skew (a few very high values): mean > median. Left-skew (a few very low values): mean < median. Median resists outliers; mean does not.
- Quiz example (iris): Sepal.Width is numeric, Species is a factor. A histogram for the width and a pie/bar chart for the species is the valid pairing.

---------------------------------------------------------------------

## PART 2. Samples, estimates and confidence intervals

### 2.1 Words
- **Parameter** = the true value for the whole population (unknown). **Statistic / estimate** = calculated from the sample. **Confidence level** = reliability of the method, chosen by you (90%, 95%, 99%).
- Clue words: "true", "real", "all" = parameter. "Sample", "survey found" = statistic.

### 2.2 The formulas
- **SE (standard error) of a mean = s / sqrt(n)**. Square-root n FIRST, then divide. Never divide by n.
- **CI for a mean** = x-bar +/- multiplier x s / sqrt(n). [SLIDES]
- **CI for a proportion** = p +/- z x sqrt(p(1-p)/n). [SLIDES] Valid when np > 5.
- Margin of error = multiplier x SE. Width = 2 x margin.
- The CI is centred on the sample mean: centre = (lower + upper)/2, margin = (upper - lower)/2.

### 2.3 z or t? (for a mean)
| Situation | Use |
|---|---|
| Small sample (n < 30) and s estimated from the sample | **t**, df = n - 1 |
| Large sample (n >= 30) | z = 1.96 for 95% (t gives nearly the same, slightly wider) |
| Proportion | z (normal), check np > 5 |
| Data clearly not Normal, small sample | bootstrap (or be cautious) |
- In R: `t.test(x)` gives a CI for a mean. `prop.test(count, n)` gives a CI for a proportion. `qnorm(0.975) = 1.96`, `qt(0.975, df)`.
- t is NEVER narrower than z. As n grows, t falls toward z.
- [SLIDES] numbers: rivets n = 12, t = 2.20, CI (3.92, 4.36). n = 30: z gives (24.4, 37.5), t gives (24.1, 37.8).
- Why t [GENERAL]: s is only an estimate of the true SD, and with few data it is shaky. t is a cautious multiplier to allow for that.

### 2.4 What makes a CI wider or narrower (full table)
Width = 2 x multiplier x s / sqrt(n). Change ONE thing at a time, everything else the same.

| Change | Effect | Reason |
|---|---|---|
| Confidence 90% -> 95% -> 99% | WIDER | bigger multiplier |
| Confidence 99% -> 90% | NARROWER | smaller multiplier |
| Bigger n | NARROWER | SE = s/sqrt(n) falls |
| Smaller n | WIDER | SE rises (and t is larger) |
| Bigger s (more spread in data) | WIDER | SE rises |
| Smaller s | NARROWER | SE falls |
| Use t instead of z | WIDER | t multiplier is bigger |
| Nothing changes | SAME | |
| Two changes in opposite directions (e.g. 99% confidence AND bigger n) | cannot tell without numbers | one widens, one narrows |

- The centre does not move when you change the confidence level. Only the width changes.
- To halve the margin of error: x4 the sample size. To cut it to a third: x9. Doubling n divides the margin by 1.41, not 2.
- Higher confidence is bought at the price of precision (a vaguer range).
- A larger sample reduces random error. It does NOT fix bias (e.g. a voluntary online poll).

### 2.5 What "95%" means (and does not)
- Correct: "If we repeated the sampling many times, about 95% of the intervals built this way would contain the true parameter." (Informal [SLIDES] version: "we are 95% confident the true value is in the interval".)
- Wrong: "95% of the people are in the interval." "95% chance the sample mean is in it" (it is the centre, always inside). "The sample mean is exactly the true mean." "A 99% interval would be narrower."
- A CI is about the PARAMETER (population), not about the sample, not about individuals.
- Quiz pattern: of four statements, pick the repeated-sampling one. A statement such as "the CI shows the sample proportion lies between a and b" is useless: the sample proportion is already printed and sits at the centre.

### 2.6 Using a CI to check a claim
- Claimed value INSIDE the 95% CI: consistent, we cannot rule it out. (Do not say "the claim is true / the same".)
- Claimed value OUTSIDE: evidence against the claim.
- Example: claim 50 hours, CI (44.2, 48.6): 50 is outside, so evidence against. "Close to" is irrelevant.

### 2.7 Bootstrap [SLIDES]
Resample WITH replacement (same size as the data), compute the statistic, repeat about 1000 times, take the 2.5th and 97.5th percentiles as a 95% CI. Non-parametric: no distribution assumed. Use it when the data are not close to Normal.

### 2.8 When use a CI and when a test? [COURSE QUIZ]
- Use a **CI** to estimate a range of plausible values for a parameter. Use a **test** to check a specific claim. They agree (see 3.4).

---------------------------------------------------------------------

## PART 3. Hypothesis tests and p-values

### 3.1 Steps [SLIDES]
1. State H0 and H1. 2. Compute the test statistic = (estimate - H0 value) / SE. 3. Get the p-value. 4. Compare p with alpha (0.05): p <= alpha means reject H0.

### 3.2 Writing H0 and H1 (a very common question)
- **H0 always has "=" and the claimed/old value.** H1 is what you suspect.
- "Is it different?" -> two-sided: H0: p = 0.35, H1: p != 0.35.
- "Did it increase?" -> one-sided: H0: p = 0.35, H1: p > 0.35. [COURSE QUIZ: phone upgrade offer]
- "Is it lighter than 0.5 kg?" -> H0: mu = 0.5, H1: mu < 0.5. [COURSE QUIZ: pasta, answer function t.test]
- H0 uses the OLD or CLAIMED value (0.35), NEVER the new sample value (0.45). The sample value only goes into the test statistic.
- H0 and H1 are statements about the POPULATION (mu, p), never about x-bar or p-hat.
- You cannot write H0 and H1 without a claim or a question. A sample mean and SD alone (e.g. mean 142, SD 10) do not give hypotheses. [COURSE QUIZ]
- A two-group comparison: H0: difference = 0 (not zero in a one-sample test: there H0 is the claimed value, e.g. 9.5).

### 3.3 Reading the p-value
- p = probability of a result at least this extreme IF H0 were true.
- Small p = surprising under H0 = doubt H0. Big p = not surprising = no evidence against H0.
- Distance from the claim: far -> big |test statistic| -> SMALL p -> reject. Close -> test statistic near 0 -> big p -> do not reject. The sign of the test statistic does not matter, only its size.

| p-value | alpha = 0.05 | alpha = 0.01 |
|---|---|---|
| 0.0001 | reject | reject |
| 0.01 | reject | reject (p <= alpha) |
| 0.0252 | reject | do NOT reject |
| 0.03 | reject | do NOT reject |
| 0.09 | do NOT reject | do NOT reject |
| 0.30 | do NOT reject | do NOT reject |

Correct statements (use these):
- "If H0 is true, there is a 3% probability of a result this extreme or more." (p = 0.03) [COURSE QUIZ]
- "p <= 0.05, so we reject H0: there is evidence that the true value differs from the claim."
- "p > 0.05, so we do not reject H0: there is insufficient evidence against it."

Wrong statements (traps):
- "3% probability that H0 is true." / "97% probability H1 is true."
- "p = 0.0252 is the probability that the true mean is 3.8."
- "Not rejecting H0 proves H0." (Compare court: not guilty is not innocent.)
- "The p-value tells us the effect size." / "A test shows the data are Normal." (A t-test does not test Normality. `shapiro.test` does.)
- "The p-value is the probability that the two variables are independent."

### 3.4 CI and test agree (two-sided, same alpha)
| H0 value | Is it in the 95% CI? | p | Decision |
|---|---|---|---|
| claimed value (one-sample) or 0 (difference) | inside | > 0.05 | do not reject |
| same | outside | < 0.05 | reject |
Example: t.test output with CI (3.10, 4.50), claim 3.0. 3.0 is outside, p = 0.0252 < 0.05: reject at 5%. This agrees. [COURSE QUIZ]

### 3.5 Reading t.test output line by line
```
One Sample t-test
t = 2.31, df = 49, p-value = 0.0252
alternative hypothesis: true mean is not equal to 3
95 percent confidence interval: 3.10 4.50
mean of x 3.8
```
- t = test statistic (2.31 SEs from 3). df = n - 1 = 49, so n = 50. p-value = 0.0252. "alternative hypothesis" line tells you the H0 value and whether it is two-sided. CI = for the true mean. Last line = sample mean (centre of the CI: (3.10 + 4.50)/2 = 3.8).
- Welch two-sample: df is NOT a whole number (e.g. 174.45). That is the clue that unequal variances were allowed.

### 3.6 Which test? (full picker)
| Data and question | Test / function |
|---|---|
| One mean vs a claim, or CI for a mean | one-sample `t.test(x, mu = claim)` |
| One proportion vs a claim, or CI for a proportion | `prop.test(count, n)` (or `binom.test`) |
| Two means, DIFFERENT people in each group | two-sample (independent groups) `t.test(x, y)` |
| Two means, SAME people measured twice (before/after) | paired t-test |
| Three or more group means | ANOVA (a linear model, `lm(y ~ group)`). NOT many t-tests. |
| Is the data Normal? | `shapiro.test` (p < 0.05 means NOT Normal), Q-Q plot |
| Are two variances equal? | `var.test` |
| Two groups, data not Normal | Wilcoxon rank-sum |
| Two categorical variables (counts) | chi-squared test of independence; Fisher's exact for small counts |
| Two numerical variables | correlation `cor.test`, or simple regression |
- "One single t.test can test three fertilisers" is FALSE: a t-test compares two means. For three groups use ANOVA. [COURSE QUIZ] (Many t-tests also inflate the chance of a false positive. [GENERAL])
- prop.test is for a categorical/binary variable (proportion), t.test for a numerical variable (mean).
- shapiro.test checks Normality. It does NOT compute a CI.

### 3.7 Significant is not the same as important
- p-value: is an effect detectable? Effect size: how big is it? Report both.
- Cohen's d (two means), r (correlation), odds ratio (categorical / logistic). [GENERAL labels for d: 0.2 small, 0.5 medium, 0.8 large]
- Very large sample + tiny effect (p < 0.001, d = 0.05): "statistically significant but may not be practically meaningful". It is not an error. The p-value and effect size do not disagree: p depends heavily on n. [COURSE QUIZ]
- Errors (Type I/II): not assessed per your notes.

---------------------------------------------------------------------

## PART 4. Count data (two categorical variables)

- Data go in a contingency table of counts. H0: the two variables are independent (not associated). H1: they are associated.
- Expected count per cell = (row total x column total) / grand total.
- Chi-squared statistic = sum of (O - E)^2 / E. df = (rows - 1) x (columns - 1). A 2 x 2 table has df = 1. A 3 x 2 table has df = 2. [COURSE QUIZ: course (3) x drink (2), df = 2]
- R applies Yates' continuity correction to 2 x 2 tables (shown in the title).
- **Chi-squared or Fisher?** Check the expected counts. If any expected count < 5, use Fisher's exact (`fisher.test`). Otherwise chi-squared is fine.
- Do NOT use a t-test or ANOVA for two categorical variables.
- p <= 0.05: evidence of an association. p > 0.05: no evidence of an association (do not say "proved independent").
- Association is not causation. The test does not tell you how large the association is: use an odds ratio (1 = no association) or Cramer's V (0 to 1).
- Descriptive percentages are not a test (antibiotics example: report 3.6% vs 18.2% but never tested).
- Worked example [COURSE QUIZ, phone campaign]: table A: 17 upgraded / 57 not (n = 74); B: 35 / 62 (n = 97). Totals: upgraded 52, grand total 171. Expected (A, upgraded) = 52 x 74 / 171 = 22.5; (A, not) = 51.5; (B, upgraded) = 29.5; (B, not) = 67.5. All > 5, so Fisher is not needed. Output: X-squared = 2.8176, df = 1, p = 0.0932 > 0.05: do not reject H0. There is no significant evidence of a relationship between campaign and upgrade. Upgrade rates: A = 17/74 = 23%, B = 35/97 = 36%. A difference is visible in the sample but not statistically significant.
- Careful wording: "not significant" means "no evidence of association", which is weaker than "they are independent". If a question offers "the variables were independent" as an option, it is the closest to H0 but overstated. Choose by elimination and, if unsure, ask the lecturer.

---------------------------------------------------------------------

## PART 5. Correlation and simple regression

- r between -1 and 1. 0 = no LINEAR association. `cor.test` H0: rho = 0. Always plot first. Spearman if not Normal. Correlation is not causation.
- Model y = a + b x. a = intercept (y at x = 0). b = slope (change in y per +1 in x). **Change in y = slope x change in x.** Check units.
- Predicted value at x = a + b x. Not the same as the change in prediction when x changes.
- Coefficient p-value tests H0: that coefficient = 0. Small p = that variable is related to y.
- R-squared = share of variation in y explained (0.6062 = 60.6%). Adjusted R-squared penalises extra variables. Residual standard error = typical size of a residual in y units. F-test p-value: does the model explain more than nothing?
- Four diagnostic plots: Residuals vs Fitted (random cloud = good; funnel = unequal variance; curve = wrong form). Normal Q-Q (follow the line). Scale-Location (flat = good; triangle = non-constant variance). Residuals vs Leverage (influential points, Cook's distance).
- High R-squared and a significant slope are not enough: check the plots.

---------------------------------------------------------------------

## PART 6. Choosing and reading a linear model

### 6.1 Which model? [SLIDES]
| Response (y) | Explanatory | Model |
|---|---|---|
| Numerical | one numerical | simple regression `lm(y ~ x)` |
| Numerical | several numerical | multiple regression |
| Numerical | categorical only | ANOVA `lm(y ~ f)` |
| Numerical | numerical + categorical | ANCOVA `lm(y ~ x + f)` |
| Binary (two categories) | anything | logistic regression `glm(y ~ ..., family = binomial)` |
| Two categorical variables only | none | chi-squared / Fisher |
- Name the DEPENDENT variable first (what you want to explain or predict), then check its type.
- Quiz patterns: loan status (paid/defaulted) is binary: logistic. Blood pressure (number) explained by age, treatment, weight (mix): linear regression, not logistic. A categorical explanatory variable does NOT stop you using a linear model: it enters as dummy columns. [COURSE QUIZ]
- Categorical groups: the first level is the reference; each coefficient is the difference from it.
- `lm(score ~ course + GPA)` (ANCOVA): one categorical + one numerical explanatory. To test whether course matters, compare the model with and without it (`anova(reduced, full)`).
- The hypothesis of ANOVA: "no difference in the mean across all groups".

### 6.2 Reading summary(lm) output (ozone example) [COURSE QUIZ]
```
ozone ~ rad + temp + wind
(Intercept) -64.23   p 0.006 **
rad           0.0598 p 0.011 *
temp          1.6512 p 2.4e-09 ***
wind         -3.3376 p 1.5e-06 ***
Residual standard error: 21.17 on 107 df
Multiple R-squared: 0.6062   Adjusted R-squared: 0.5952
F-statistic: 54.91 on 3 and 107 DF, p-value < 2.2e-16
```
- Sign of the estimate = direction: temp +1.65 (positive effect: more temp, more ozone). wind -3.34 (negative effect). rad positive and smaller.
- Stars/p-value: each variable is significant (all p < 0.05).
- Model explains 60.6% (R-squared), NOT 54%. Adjusted is 59.5%.
- F-test p < 2.2e-16: the model IS significant overall.
- Each coefficient = effect of that variable holding the others fixed.
- n = df + number of coefficients = 107 + 4 = 111 observations.

### 6.3 Multiple regression and model building [SLIDES]
- Parsimony: simplest adequate model. Remove non-significant terms one at a time (interactions first, then variables). `step()` and AIC (lower is better).
- Multicollinearity: predictors that are highly correlated. Check with `vif()` (above 5 is a worry).
- Data quality: look for invalid, implausible, missing, duplicated data. Document actions. Never delete values you simply dislike.

### 6.4 Logistic regression [SLIDES]
- Use when the response is binary. Coefficient = change in log-odds. **Odds ratio = exp(coefficient)**. OR > 1: odds go up. OR < 1: odds go down. OR = 1: no effect.
- Infection example: weight OR 0.79, so the odds of infection fall by about 21% per unit weight.

---------------------------------------------------------------------

## PART 7. How to write answers that earn marks ("say WHY")
- Use "because": name the variable type, then the method. E.g. "Hours is numerical and course is categorical, so side-by-side boxplots show the distribution of hours by course."
- State assumptions (random sample, roughly Normal, independent groups).
- Use cautious wording: "there is evidence", "we cannot rule out", "not enough evidence". Never "proves".
- Quote the numbers from the output (p-value, CI, estimate) and what they mean in context.
- Distinguish statistical significance from practical importance.

---------------------------------------------------------------------

## PART 8. Mistake list (your personal watch list)
1. Dividing by n instead of sqrt(n) for SE, or n instead of n - 1 for SD.
2. Saying "far from the claim = do not reject". It is the reverse.
3. Treating a claimed value inside a CI as proven. Say "cannot rule out".
4. Mixing up ranks and values for quartiles.
5. Answering "squares, then add" instead of distances from the mean for SD.
6. Mean for a categorical variable. Histogram for a categorical variable.
7. Using a statement about the SAMPLE when the CI is about the POPULATION.
8. Reading R-squared wrongly (0.6062 is 60.6%).
9. Arithmetic order: 3 + 2 x 5 = 13.
10. Writing H0 with the new sample value instead of the old/claimed value.

---------------------------------------------------------------------

## Progress log
- Parts 1 to 6 written first; Parts 9 to 14 added later (see end of file).


---------------------------------------------------------------------
---------------------------------------------------------------------

# PART 9. EVERY exam wording for CI width (read this as a list)

The only formula you need: **width = 2 x multiplier x s / sqrt(n)**. Ask three things: (1) did the multiplier change? (confidence level, z vs t) (2) did s change? (3) did n change?

| Exam wording | Answer | Why |
|---|---|---|
| "Sample size gets bigger" | narrower | SE smaller |
| "Sample size gets smaller" | wider | SE bigger |
| "Higher confidence level (95% -> 99%)" | wider | bigger multiplier |
| "Lower confidence level (95% -> 90%)" | narrower | smaller multiplier |
| "More variable data / larger SD" | wider | SE bigger |
| "Less variable data / smaller SD" | narrower | SE smaller |
| "Use t instead of z" | wider | bigger multiplier |
| "Use z instead of t" (large n) | about the same, slightly narrower | |
| "Collect 4x as much data" | half as wide | sqrt(4) = 2 |
| "Collect 100 more (n 25 -> 125)" | narrower (by what factor: sqrt(5) = 2.2) | |
| "Same data, same level, same n" | same | |
| "Bigger n AND higher confidence" | cannot say without numbers | opposite effects |
| "CI for a different sample of the same size" | different centre, similar width | each sample has its own mean |
| "Does the CI get narrower if we collect biased data in bulk?" | narrower, but still wrong | size reduces random error, not bias |
| "Margin of error halves" | n was multiplied by 4 | |
| "CI (6.2, 7.4): find the mean and margin" | mean 6.8, margin 0.6 | (lower + upper)/2 and (upper - lower)/2 |

---------------------------------------------------------------------

# PART 10. Every graph / summary combination (what comes for what)

| Variables | Graph | Summary | Do NOT use |
|---|---|---|---|
| 1 categorical (nominal/binary) | bar chart (pie chart acceptable) | frequency table, proportions | histogram, boxplot, mean, SD |
| 1 categorical, ordinal | bar chart IN ORDER | frequency, cumulative frequency | histogram, mean |
| 1 numerical continuous | histogram, boxplot | mean/median, SD/IQR, range | pie chart, bar chart |
| 1 numerical discrete (counts) | bar chart or histogram | mean/median, SD | pie chart |
| numerical by category (hours by course) | side-by-side boxplots, histograms per group | mean/median per group | one pie chart; bar chart of IDs |
| 2 numerical | scatter plot | correlation r | boxplot, pie chart |
| 2 categorical | contingency table, grouped or stacked bar chart | counts, row/column proportions | scatter plot, correlation |
| numerical over time [GENERAL] | line plot | trend | pie chart |
| model residuals | residual plots (the 4 plots) | | |
- Pie chart: only for ONE categorical variable and few categories.
- Bar chart of counts per category shows counts, NOT the distribution of a numeric variable.
- Histogram: continuous only. Don't join the bars: bins are touching.
- Boxplot shows: median line, box = Q1 to Q3, whiskers, dots = outliers (beyond 1.5 x IQR). Use it to compare groups.
- Measures of location: mean, median, mode. Spread: range, IQR, SD, variance. Not mixed up.
- Variance is in squared units. SD is in the original units.
- Presenting data [GENERAL, week 7 not in repo]: label axes with units, honest scales, show uncertainty (CI), don't join unordered categories with a line, don't use 3D or too many colours.

---------------------------------------------------------------------

# PART 11. Modern Data (CS5702) from your slides

**Rich data [SLIDES W2]**
- 4 Vs: Volume, Variety, Velocity, Veracity (quality and trustworthiness).
- Data kinds: structured vs unstructured; temporal vs spatial; human vs machine; static vs streaming; public vs private.
- A database is a collection of tables. Join them into one rectangular data frame (rows = observations, columns = variables).
- R holds data in RAM: need about 2x RAM compared with raw size. Solutions for big data: `bigmemory`, `ff`, `data.table`, parallel computing.

**Engineering or hacking [SLIDES W3]**
- NHS COVID case: results stored in an old .xls file with a row limit (about 65K); cases past it were silently dropped. Lesson: tools have limits, check them.
- **Reproducible** = same data + same code gives the same result. **Replicable** = new data gives similar findings.
- **FAIR** = Findable, Accessible, Interoperable, Reusable.
- **Metadata** = data about data (meaning of each variable, units, valid ranges, date format). Without it you get "mystery data sets".
- Good code: readable names, comments, layout, user-defined functions (reuse, change in one place). A function has a name, arguments, a body, and a return value.
- `install.packages()` once; `library()` every session.
- Keep raw data read-only. Use RStudio projects. Consider GitHub for version control.
- Generative AI writes plausible code that can be wrong; you must understand enough to check it.

R basics to recognise: `str()` shows variable types; `summary()` shows ranges, counts and NAs; `dim()` rows x columns; `na.omit()` deletes rows with NAs; `read.csv()` / `write.csv()`; `head()`; `$` selects a column. `str` says what kind of box a column is; `summary` says what is inside the boxes.

---------------------------------------------------------------------

# PART 12. NLP (text) from your slides (CS5702 Lecture 7 file)

- NLP turns unstructured text into structured numbers. Tasks: sentiment analysis, named entity recognition (NER), translation, summarisation, question answering, speech to text, OCR.
- **Pipeline:** (1) pre-process (lower case, punctuation, stop words, stemming/lemmatisation), (2) tokenise, (3) vectorise (one-hot, TF, TF-IDF, embeddings), (4) model.
- **Corpus** = collection of texts. **Document** = one text. **Token** = a unit, usually a word.
- **N-gram** = N neighbouring tokens. X words give X - (N - 1) n-grams. 6 words: 5 bigrams, 4 trigrams.
- **Stop words** = common filler words (is, of, the). Adapt the list to your topic.
- **Stemming** chops endings by rules (fast, may give non-words: studies -> studi). **Lemmatisation** gives the dictionary form (went -> go, mice -> mouse).
- Supervised text classification: labelled examples (past tickets), train/test split (e.g. 70/30), evaluate on unseen data.
- Regression predicts a number. Classification predicts a class.
- R tidytext: `unnest_tokens` (one token per row, lower-cased, punctuation removed), `anti_join(stop_words)`, `count(word, sort = TRUE)`.
- Word cloud: quick first impression; sizes are hard to compare and long words look bigger. Bar chart: exact counts.

**General knowledge (not in your repo) [GENERAL]**
- *Sentiment analysis:* score text as positive/negative/neutral, usually with a lexicon (word list with scores) or a model. Weak on negation ("not good"), sarcasm, context.
- *PCA:* combines many correlated variables into a few uncorrelated components that keep most of the variance. Look at the proportion of variance explained (scree plot). *Autoencoders:* a neural network version that compresses and reconstructs data.
- *Data quality / imputation:* kinds of problem: invalid (impossible), implausible, missing, inconsistent, duplicated. Mean imputation keeps the mean, shrinks the spread, weakens correlations, can create impossible values (1.5 children). Alternatives: median, regression, multiple imputation, or leave as NA and report it.
- *Outliers:* z-score (far from the mean in SDs), boxplot rule (beyond 1.5 x IQR). ANOVA is not an outlier method. Unusual is possible; impossible is an error.

---------------------------------------------------------------------

# PART 13. Section B templates (written answer, graded F to A*)

Always: **state assumptions, quote numbers, give reasons.** Match length to marks. No code, no new calculations.
- *Describe the data:* number of rows and columns, each variable's type and meaning, ranges and typical values, category counts and balance, missing values, relationships (r), one sentence of overall context.
- *Data quality problems:* for each: **which column, how many, why it is a problem, what you would do.** Use the categories: impossible, implausible, missing, inconsistent, duplicated.
- *Further checks:* by variable: is id unique; are labels consistent (typos); hidden codes (99, -999); impossible or suspicious values; duplicated rows; units and definitions in the metadata; outliers; is the sample representative; why values are missing.
- *Interpret a test (e.g. Welch t-test):* what is compared, what the plot shows, the statistic, p-value and CI (and direction), significant or not, how big, assumptions (independent groups, roughly Normal), caveats (not causal, not adjusted).
- *Judge a model (e.g. lm):* what is the response and the predictors, why is the model type appropriate, what each coefficient means (sign, size, p-value), fit (R-squared), what is questionable (a non-significant variable, missing data, outliers).
- *Diagnostics:* for each plot say what you see, what it means, and how to improve (transform, add a term, remove or investigate points).
- *Which analysis for a new question:* name the variables and their types, then the model or test, then assumptions.

---------------------------------------------------------------------

# PART 14. TRAP BANK: "you can go wrong here, so check this"

Format: SITUATION -> the slip -> the check -> the correct move.

1. **Question shows a number computed from a sample** -> you call it a confidence level or a parameter -> check: "was it calculated from the sample?" -> statistic.
2. **SE** -> you divide by n, or forget the square root -> check: square-root n first -> SE = s/sqrt(n). (Correct SE for s = 4.9, n = 30 is 0.89, not 0.16.)
3. **"How many times bigger must n be to halve the margin?"** -> you say 2 -> check: sqrt -> answer 4.
4. **"A statement about 95% CI"** -> you pick one that talks about the sample mean or the people -> check: "is it about the population mean and about repeated samples?" -> choose the repeated-sampling statement.
5. **"True proportion"** -> you think it cannot exist -> it is the unknown parameter; the CI is our way of capturing it.
6. **"Select ALL that apply"** -> you stop at one answer -> check every option, one at a time. (Categorical summaries: frequency table, proportion, bar chart. All three.)
7. **A "technically true" option vs the textbook definition** -> you pick the odd true-sounding one -> choose the option that states what the method is FOR.
8. **p-value and distance from the claim** -> you say "far from the claim means do not reject" -> check: far = big test statistic = small p = REJECT.
9. **Comparing p with alpha** -> you ignore a stricter alpha -> check: reject only if p <= alpha. p = 0.0252: reject at 0.05, NOT at 0.01.
10. **"Do not reject H0"** -> you write "H0 is true" -> write "not enough evidence against H0".
11. **p-value meaning** -> you say it is the probability H0 is true -> write "probability of a result this extreme IF H0 is true".
12. **Writing H0/H1** -> you put the new sample value in H0 -> H0 = the claimed/old value with "=", H1 = your suspicion.
13. **Two groups: paired or independent?** -> you guess -> check: same people twice = paired; different people in each group = independent.
14. **Three groups** -> you pick a single t-test -> use ANOVA.
15. **Counts in a table** -> you pick t-test or ANOVA -> chi-squared (or Fisher if any expected count < 5).
16. **chi-squared not significant** -> you say "proved independent" -> "no evidence of an association".
17. **R-squared 0.6062** -> you call it 54% or 6% -> it is 60.6%. Use "Multiple R-squared" or adjusted, and say which.
18. **Regression sign** -> you read size only -> the sign of the estimate gives the direction; the p-value gives the evidence.
19. **Model choice** -> you pick logistic because of a categorical explanatory variable -> only a categorical (binary) DEPENDENT variable needs logistic.
20. **"Odds ratio" below 1** -> you say odds rise -> OR < 1 = odds fall.
21. **Skew** -> you mix up left and right -> the tail side names the skew. Right-skew: mean > median. Left-skew: mean < median.
22. **Adding a constant to all values** -> you change the SD -> the mean shifts by that constant, SD unchanged. Multiplying changes SD by the same factor.
23. **SD vs variance** -> you quote the wrong units -> SD in original units, variance in squared units.
24. **Quartiles** -> you confuse the rank (position) with the value -> position = 1 + (k/100)(n - 1), then read the value at that rank.
25. **SD arithmetic** -> you subtract neighbouring values -> use distances from the MEAN, then square, add, divide by n - 1, square-root.
26. **Histogram for a category** -> histograms are for continuous data. Bar chart for categories.
27. **Pie/bar chart of a numeric variable** -> no. Histogram or boxplot.
28. **Scatter plot with a category** -> a scatter plot needs two numeric variables.
29. **A claimed value inside the CI** -> you write "the claim is the same / proven" -> write "we cannot rule it out".
30. **Claimed value just outside the CI (50 vs upper bound 48.6)** -> you say "close, so supported" -> outside = evidence against.
31. **Large sample, p tiny, effect size tiny** -> you call it an error -> it is significant but possibly not important.
32. **Mean imputation** -> you say it keeps everything -> it keeps the mean, shrinks the spread, can create impossible values.
33. **Arithmetic order** -> 3 + 2 x 5 = 13, not 25.
34. **Predicted value vs change in prediction** -> "predicted y at x" = a + bx. "Change in y when x changes" = slope x change in x.
35. **t is narrower for small n** -> NEVER. t is wider.
36. **Voluntary response poll** -> you say the sample is too small -> the problem is bias (self-selection), not size.
37. **Quick check before submitting any MCQ:** name the variable types, name what is asked (describe/estimate/test/model), pick from the tables above, then check each wrong option and say why it is wrong.

---------------------------------------------------------------------

## Progress log (updated)
- Parts 1 to 14 written. Not yet in this file: worked answers to the rest of set 2 (Q7 to Q10) in the "answer / why not the others" format, and Week 10 set (written in chat, to be added).
