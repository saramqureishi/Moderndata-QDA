# CS5802 Exam Notes (QDA + Modern Data)

Source: the course repo (lecture slides, labs, exam overview, Jan 2025 paper).
Labels used below:
- **[SLIDES]** = taken from your lecture slides.
- **[GENERAL]** = standard statistics or data science knowledge I added, NOT checked against your slides. Verify against Brightspace.
- **[PAPER]** = comes from the Jan 2025 paper.

---------------------------------------------------------------------

## 0. How the exam works [SLIDES: CS5802_ExamIntro]

- 2 hours, closed book, on campus, on WiseFlow. No code writing and no new analysis.
- **Section A:** about 15 to 18 MCQs. You MUST pass it. Pass = guaranteed C- overall.
  Question types: pick one of 4 or 5 options, or match items from two lists. Wrong answers score 0.
- **Section B:** one data analysis question, split into sub-questions with marks. You get background and R output. Graded F to A*.
  Final grade = the better of (C-, Section B grade). Example: C- and A gives A; C- and D gives C-.
  If you are capped at C- (resit without mitigation), Section B makes no difference.
- Tips from the lecturers: QDA and Modern Data overlap, so don't map a question to one module. Read each question twice. Check the marks per sub-question. In Section B **explain the reasons** for your answers. If short on time, sketch the gist. State your assumptions.
- Questions test reasoning, understanding, comparing, planning and problem solving.

Jan 2025 paper layout [PAPER]: Section A has 16 questions (mostly 1 mark, with Q9, Q13 and Q15 worth 4 and Q14 worth 2). Section B has 6 sub-questions: QB.1 = 25, QB.2 = 10, QB.3 = 20, QB.4 = 20, QB.5 = 10, QB.6 = 15.

---------------------------------------------------------------------

## 1. Data types and exploring data [SLIDES: lec1, CS5702 W2]

**Variable types**
- Categorical: records which category. Binary = 2 categories. (Nominal: country, sex. Ordinal: Likert scale.)
- Numerical: discrete or continuous. (Interval: temperature in C. Ratio: length, weight. Absolute: counts.)
- Warning: a number can be a category (e.g. gender coded 1/2, group coded 1/2). Always check the metadata. A mean of a coded category is meaningless.
- An `id` column is a label, not a quantity. Don't compute on it.

**R data types:** numeric, integer (`10L`), character, logical (TRUE/FALSE), factor (categories with levels).
- Data type decides which operations make sense. `min()` of a logical vector treats TRUE as 1 and FALSE as 0, which is a surprise.
- Vector = repeating group of the same type. List can mix types. Data frame = aligned vectors (columns).

**Describing one variable**
- Categorical: frequency, relative frequency, cumulative frequency. Plots: bar chart, pie chart.
- Numerical:
  - Location: mean (affected by extreme values), median (not affected), mode.
  - Spread: range, IQR (75th minus 25th percentile), standard deviation, variance.
  - Plots: histogram, boxplot (median, quartiles, outliers).
- Sample SD uses n-1 (R's `sd()` does this): s = sqrt( sum((x - xbar)^2) / (n-1) ).
- Weighted mean = sum(w*x) / sum(w).
- Mean imputation effect (worked reasoning): filling a gap with the mean leaves the mean unchanged but makes the average distance from the mean smaller, so the spread shrinks.

**R functions** [PAPER]:
- `str(DF)`: structure and types. `summary(DF)`: descriptive stats per column (min, quartiles, mean, max, NA count; counts for factors). `dim(DF)`: rows and columns. `head()`: first 6 rows. `tail()`: last 6 rows.
- `na.omit()`: deletes rows with any NA.
- Define a function: `multiply <- function(x, y) { x * y }`.
- `read.csv()` imports a CSV into a data frame. `write.csv()` saves one. Use UTF-8 encoding to avoid character problems.

**Reading `str` vs `summary`:** `str` tells you what kind of box each column is. `summary` tells you what is inside the boxes (range, NAs, counts).

---------------------------------------------------------------------

## 2. Samples, populations and confidence intervals [SLIDES: lec2]

- Population = whole group of interest. Sample = the data you have. Inference = using a sample to say something about the population.
- Gumball machine idea: each sample of 10 sweets gives a different count of red. Take many samples and you see how much the estimate varies.
- **Confidence interval (CI):** a range of plausible values for the true parameter. 95% CI is typical. More confidence = wider interval. Larger sample = narrower interval.
- CI for a proportion: p +/- z * sqrt(p(1-p)/n). Valid for large samples (heuristic: np > 5). Example: prop.test(45, 100) gave about (0.35, 0.55).
- CI for a mean: xbar +/- t * s / sqrt(n).
  - Use the t distribution when n is small (n < 30) and the SD is estimated from the sample. t gives wider intervals. Use z (1.96 for 95%) for large samples.
  - `qnorm(0.975)` = 1.96. `qt(0.975, df)` for t. df = n - 1.
- If data is not close to Normal: bootstrapping (resample with replacement, compute the statistic many times, use the 2.5th and 97.5th percentiles as the CI). Non-parametric = no distribution assumed.
- Central Limit Theorem [SLIDES week-2 extension, not assessed]: averages of repeated samples are approximately Normal.
- Binomial = number of successes in n trials. Poisson = counts (mean = variance). Normal = bell curve. Not assessed in depth.
- R prefixes: d = density, p = cumulative probability, q = quantile, r = random.

---------------------------------------------------------------------

## 3. Hypothesis testing [SLIDES: lec3]

**The four steps**
1. State H0 (nothing special, e.g. mean = 143) and H1 (not equal).
2. Compute the test statistic.
3. Get the p-value: the probability of a result at least this extreme IF H0 were true.
4. Compare p with alpha (usually 0.05). p <= alpha: reject H0. Otherwise: do not reject. ("If the p-value is low, the null must go.")

**Key interpretation rules**
- Not rejecting H0 does NOT prove H0 true. It means not enough evidence.
- The p-value is not the probability that H0 is true.
- A CI and a two-sided test agree: if the claimed value is outside the 95% CI, p < 0.05.
- For a comparison of two groups, the CI is for the difference, and "nothing special" = difference of 0. For a one-sample test against a value (e.g. 9.5), the claimed value is what you check, NOT zero. Practice Q1 option E is a trap for this.
- 0.05 is a convention. State the alpha you use.

**Which test?**

| Question | Test in R |
|---|---|
| One mean against a value | one-sample `t.test(x, mu = ...)` |
| One proportion | `prop.test`, `binom.test` |
| Is data Normal? | Q-Q plot (should be a straight line); `shapiro.test` (H0 = Normal, p < 0.05 means NOT Normal); K-S test |
| Equal variances in two samples? | `var.test` (F test) |
| Two means, independent samples | `t.test(x, y)`. R uses Welch automatically if variances are unequal. A non-integer df (like 174.45) signals Welch. |
| Two means, not Normal | Wilcoxon rank-sum (non-parametric, optional) |
| Two categorical variables | chi-squared; Fisher's exact if small counts |

**Errors (not assessed per the slides):** Type I = reject H0 when true (probability alpha). Type II = fail to reject when H0 false. Power = 1 - beta.

**Effect size** [SLIDES]: a p-value says if an effect is detectable; effect size says how big it is.
- Cohen's d (two means). Garden example: d = -1.73 (large).
- Pearson r (correlation).
- Odds ratio (categorical or logistic).
- Report both p-value and effect size. [GENERAL] common labels for d: 0.2 small, 0.5 medium, 0.8 large.

**Worked output to recognise (garden ozone):** Welch two-sample t-test, t = -3.873, df = 18, p = 0.0011, 95% CI (-3.08, -0.92), means 3 and 5. The CI excludes 0 and p < 0.05, so the means differ significantly.

---------------------------------------------------------------------

## 4. Count data and tables [SLIDES: lec4]

- Counts in a contingency table. H0 = the two categorical variables are independent.
- Expected count per cell: E = (row total x column total) / grand total.
- Chi-squared statistic: sum of (O - E)^2 / E. `chisq.test(table)`. df = (rows-1) x (cols-1).
- R applies a continuity correction to 2x2 tables, so manual results differ unless `correct = FALSE`.
- **If any expected count is < 5, use Fisher's exact test** (`fisher.test`). R's `chisq.test` will still give a p-value with only a quiet warning ("approximation may be incorrect"). Check the expected counts first.
- Eye/hair example: chi-squared = 35.34, far above the critical value 3.84 (df = 1), so reject independence.
- Antibiotics example: researchers reported percentages (3.6% vs 18.2%) but never tested the hypothesis. Lesson: descriptive numbers are not a test.
- Effect sizes: odds ratio (1 = no association), Cramer's V (0 to 1). Antibiotics odds ratio about 5.8.
- McNemar's test for matched/paired categories (optional). Bonferroni: divide alpha by the number of tests when running many (optional). Simpson's paradox: an association in pooled data can reverse when split by a third variable (optional).
- Dependent variable is binary, so later: logistic regression.

---------------------------------------------------------------------

## 5. Correlation and simple linear regression [SLIDES: lec5]

**Correlation**
- r is between -1 and 1. 0 = no linear association. +/-1 = perfect linear relation.
- `cor()` gives r. `cor.test()` gives r and a p-value. H0: rho = 0.
- Correlation does not imply causation.
- If data is not Normal, use Spearman's correlation (based on ranks).
- Always plot first (scatter plot). Look at direction, shape (linear or curved), outliers, changing spread.
- Anscombe's quartet: four very different datasets with the same means, variances, correlation and regression line. Always plot.
- Don't mix up r with the p-value. A value like 3.4e-12 is a p-value, not a correlation.

**Regression**
- Model: y = a + b x. a = intercept (y when x = 0). b = slope (change in y per +1 in x).
- Change in y = slope x change in x. Check UNITS (mm vs cm).
- Fitted by least squares (minimise the sum of squared residuals SSE). Residual = observed - fitted.
- Cars example: stopping distance = -17.63 + 3.90 x speed. At speed 21: 64.2.
- **Reading `summary(lm)`**
  - Coefficient p-value: tests "that coefficient = 0". Small p means that variable is related to y.
  - R-squared = SSR/SSY = share of variation in y explained. 0 to 1. Adjusted R-squared penalises extra variables.
  - F-statistic and its p-value: tests whether the model as a whole explains more than nothing. Size of F is not important; its p-value is.
  - Residual standard error: typical size of a residual, in y units.
- **R-squared and a significant slope are NOT enough.** Check the plots (the decay example had R-squared 0.76 but curved residuals).
- **Diagnostic plots (`plot(model)`)**
  1. Residuals vs Fitted: should look like a random cloud around 0. A funnel = unequal variance (heteroskedasticity). A curve = wrong functional form.
  2. Normal Q-Q: points should follow the diagonal. S or banana shape = non-Normal. Heavy tails = ends curve away.
  3. Scale-Location: a triangle shape = non-constant variance.
  4. Residuals vs Leverage with Cook's distance: finds influential points.
- Assumptions: linear relationship, independent errors, constant variance, Normal errors.
- Transformations: log(y) for a decay or right-skewed response (not possible if y has zeros or negatives); polynomial terms; `nls`; GAMs.
- Regression is for continuous response and continuous explanatory variable(s).

---------------------------------------------------------------------

## 6. Linear models with categories (ANOVA/ANCOVA) and ablation [SLIDES: lecture7-2026]

- One framework: **`lm(y ~ ...)`**.

| Explanatory variables | Textbook name | R |
|---|---|---|
| one numerical | regression | `lm(y ~ x)` |
| categorical only | ANOVA | `lm(y ~ f)` |
| numerical + categorical | ANCOVA | `lm(y ~ x + f)` |

- For 2 groups, `t.test(var.equal=TRUE)`, `lm`, and `aov` give the same answer (t squared = F).
- `aov` is `lm` shown as an ANOVA table. In this module, describe all of them as linear models and justify by variable types.
- Categories enter as 0/1 dummy columns; the first level is the reference level. For ozone: intercept = mean of garden A (3), `gardenB` coefficient = difference B minus A (2).
- Why the F-test works: if group means differ, the sum of squared residuals from group means is smaller than from the overall mean.
- `lm(y ~ x + z)`: one slope, different intercepts per level. `lm(y ~ x * z)`: also a different slope per level (interaction).
- Exam-grade example: coursework grade `current_grade` did not matter (p = 0.49) once study `technique` was in the model; technique was significant (B: -4.78, C: -8.43 relative to A).
- Interaction: the effect of one factor depends on another (non-parallel lines).
- **Ablation study** (in the slides): switch off components and compare scores. It is a linear model with on/off factors. Compare nested models with `anova(reduced, full)`. Absence of evidence is not evidence of absence. Adding a covariate (task difficulty) raised R-squared from 0.26 to 0.73 and shrank the standard errors. One-factor-at-a-time ablation misses interactions.

---------------------------------------------------------------------

## 7. Multiple regression and model building [SLIDES: lec8-2026]

- Y = b0 + b1 X1 + ... + bk Xk + error. Each coefficient = effect of that variable holding the others fixed.
- Problems: many variables, few rows, missing data, multicollinearity, non-constant variance, which variables to include, interactions.
- **Parsimony / Occam's razor:** simpler is better, all else equal. Prefer fewer variables, a linear model over a curved one, no interaction over interaction.
- **Minimal adequate model:** start from a justified maximal model. Remove non-significant interactions, then non-linear terms, then variables, one at a time, if the removal doesn't significantly worsen the fit. `step()` does this and records it.
- Deviance and **AIC = deviance + 2p** (lower is better; penalises parameters).
- Five model types: null, minimal adequate, current, maximal, saturated.
- **Multicollinearity:** highly correlated predictors make the role of each hard to interpret. Detect with correlation, pair plots, or `vif()`. VIF = 1: none. 1 to 5: moderate, usually no action. Above 5: potentially high. Remedy: keep one predictor, or model them separately. Watch for leakage between predictor and response.
- Transformations: log(y) to fix variance that rises with the fitted values; log or root of predictors to reduce skew; polynomial terms for curvature. After transforming, restart the process.
- **Data quality (SLIDES)**
  - Look for: invalid, implausible, missing, duplicated data. (Duplicated rows vs duplicated columns differ.)
  - Actions: ignore, replace with NA, delete, correct, impute. Justify and document whichever you choose.
  - Hidden NAs (e.g. 99, -999). Ask the data owner. Don't delete values that go against your theory. Correct or impute only if it makes sense or the owner confirms. Missingness itself can be informative.
  - Clinical trial example: negative blood pressure reduction = possible; age 12 to 99 with many 99s = suspect system default, ask owner; centres "nwp" vs "NWPH" = standardise spelling; log(y) can't be used if y has negatives.
- Keep the original data columns. Don't delete them.

---------------------------------------------------------------------

## 8. Logistic regression and choosing a model [SLIDES: lec-9]

- Use when the response is **binary** (made shot / didn't, infected / not, survived / died).
- A linear model could predict probabilities outside 0 to 1, so model the log-odds: logit(p) = log(p / (1-p)) = b0 + b1 x1 + ...
- GLM = random component (error structure) + systematic component (linear predictor) + link function. In R: `glm(y ~ x, family = binomial)`.
- **Interpretation**
  - A coefficient = the change in the log-odds per +1 in x (or per level for a category versus the reference).
  - **Odds ratio = exp(coefficient)** (`exp(coef(model))`). OR = 1: no effect. OR > 1: odds go up. **OR < 1: odds go down.**
  - Trash-ball: distance coefficient -0.8667, OR 0.42 (odds fall as distance rises). Wide orientation OR about 1.6. Good hand OR about 1.59.
  - Infection example: weight coefficient -0.238 (p = 0.0002), OR 0.79 (95% CI 0.69 to 0.89) so the odds of infection fall about 21% per unit of weight. Age (p = 0.107) not significant.
  - The intercept's OR is generally not interpreted.
- Use `step()` for variable selection. Diagnostics differ from linear models (look for outliers). With enough data, hold out a test set.
- **Model picker**

| Response | Explanatory variables | Approach |
|---|---|---|
| Numerical | all numerical | linear / multiple regression |
| Numerical | all categorical | ANOVA (linear model) |
| Numerical | mix | ANCOVA (linear model with both) |
| Binary | any | logistic regression |
| Two categorical variables only | none (just a table) | chi-squared / Fisher's exact |

- Response types that are not Normal: counts, proportions, binary, time-to-event.

---------------------------------------------------------------------

## 9. Modern Data (CS5702)

**Rich data [SLIDES: W2]**
- The 4 Vs: Volume, Variety, Velocity, Veracity (quality and trustworthiness).
- Data sources: structured vs unstructured; temporal vs spatial; human vs machine; static vs streaming; public vs private.
- Databases: collections of tables; join them into one rectangular data frame; R connects with DBI/RSQLite and SQL.
- R holds data in memory (RAM). Rule of thumb: need about 2x RAM compared with raw size. Vectors are limited to about 2 billion elements. Solutions: `bigmemory`, `ff`, `data.table`, parallel/distributed computing.
- This module focuses on "small data" in memory.

**Engineering or hacking [SLIDES: W3]**
- The NHS COVID case: test results were stored in an old `.xls` file with a row limit (about 65K), so cases past the limit were silently dropped. Lesson: data tools have limits; check them.
- Prevalence of errors in published ML experiments (22 of 49 papers had demonstrable errors).
- Make analysis **understandable and reproducible.** Reproducibility = same data and code give the same results. Replicability = new data gives similar findings.
- **FAIR data:** Findable, Accessible, Interoperable, Reusable.
- **Metadata** = data about data (meaning of each variable, units, valid ranges, date format). Without it you get "mystery data sets" (what does 03/04/26 mean?).
- Readable code: good names, comments, layout, **user-defined functions** (abstraction, reuse, maintenance in one place).
- Parts of a function: name, arguments, body, return value.
- Packages: `install.packages()` once, `library()` every session.
- Tips: keep raw data read-only, manipulate it reproducibly, use RStudio projects, consider GitHub.

**Generative AI [SLIDES: W1]:** LLMs write plausible R code, but it can be wrong. You need enough understanding to judge it. Example: a prompt for "normally distributed with negative skew" returned unskewed data (skewness 0.07); a good tool should have challenged the prompt. Ablation studies and "is the change real or noise" connect to statistics.

**NLP and text processing [SLIDES: CS5702 Lecture 7 (NLP)]**
- NLP turns unstructured text into structured numbers so computers can use it.
- Tasks: sentiment analysis, semantic equivalence, entailment, coreference resolution, information extraction, **named entity recognition (NER)**, question answering, translation, summarisation, speech to text, text to speech, OCR.
- Pipeline: (1) pre-processing (spelling, punctuation, stop words, lower case, stemming, lemmatisation), (2) tokenisation (character, word, n-gram, sentence), (3) vectorisation (one-hot, TF and TF-IDF, embeddings), then modelling.
- **Corpus** = collection of texts. **Document** = one text. **Token** = a unit, usually a word.
- **Tokenisation** splits text into units without considering word order.
- **N-gram** = N neighbouring tokens. Number of n-grams in X words = X - (N - 1). A bigram language model predicts the next word from the previous one: P(w2 | w1). Example: 6 words give 5 bigrams and 4 trigrams.
- **Stop words:** common filler words (is, of, the). tidytext has 1,149 entries. "r" is a stop word, so adapt the list to your topic.
- **Regex:** pattern for text. `[0-9]+` = one or more digits.
- **Stemming** chops endings with simple rules (fast, may not give a real word: studies -> studi; geese -> gees; went -> went). **Lemmatisation** gives the dictionary form (went -> go; better -> good; mice -> mouse).
- Sentence tokenisers can split wrongly on abbreviations ("DR.") and email addresses, so check the output.
- IT ticket pipeline: data acquisition, cleaning, pre-processing, vectorisation, build model, evaluation. It is supervised text classification with labels from past tickets or human annotators. Train/test split (e.g. 70/30). Evaluate on unseen data.
- Supervised learning: regression predicts a number; classification predicts a class.
- LLMs use the same steps at huge scale: tokenisation, embeddings, attention (Transformer), then predict the next word.
- Tidy text in R: one token per row. `unnest_tokens(word, text)` lower-cases and removes punctuation. `anti_join(stop_words)` removes stop words. `count(word, sort = TRUE)`. `ggplot` for bar charts. Joins: inner, left, right, full, anti.
- Word clouds are good for a quick first impression, but sizes are hard to compare and long words look more important. Bar charts show exact counts.
- Useful base R string functions: `paste`, `substr`, `grepl`, `strsplit`, `nchar`, `adist`.

**Not in the repo yet (so NOT from your slides). Treat as [GENERAL]:**
- *Sentiment analysis:* assigns positive/negative/neutral scores to text, usually with a lexicon (list of words with scores) or a model. Weaknesses: negation ("not good"), sarcasm, context.
- *PCA (dimensionality reduction):* combines many correlated variables into fewer uncorrelated "components" that capture most of the variance (look at the share of variance explained and the scree plot). Autoencoders do a non-linear version with a neural network.
- *Data cleaning and imputation (week 5):* missing data types (completely at random, at random, not at random). **Mean imputation:** keeps the mean but shrinks variance, weakens correlations, and can create impossible values (1.5 children). Better options: median, regression imputation, multiple imputation, or leave as NA and say how many.
- *Outlier detection:* z-score (far from the mean in SDs), boxplot rule (beyond 1.5 x IQR), scatter plot. ANOVA is **not** an outlier method. An outlier is unusual but possible; an impossible value is an error.
- *Presenting data (week 7):* a good chart shows uncertainty (confidence intervals), has labelled axes, honest scales, and doesn't connect unordered categories with a trend line. Significant weaknesses are things that mislead the reader. Black and white or a log axis are not usually significant weaknesses.
- Note: the study guide lists Week 7 as "presenting data" and Week 8 as NLP, but the repo's "Lecture 7" file is the NLP lecture. The numbering looks off, so confirm on Brightspace.

---------------------------------------------------------------------

## 10. Section B: how to answer, using the Jan 2025 paper's outputs

**What the outputs show [PAPER] (facts only; model answers are for the walkthrough):**

- `studentsDF`: 200 rows, 5 columns: `id` (int), `gender` (Factor: Female/Male), `study_mode` (Factor: FT/PT), `mean_result` (num), `attendance_rate` (num). `mean_result` is the average % score for all previous modules.
- `summary`: id 101 to 300. gender 122 F, 78 M. study_mode FT 92, PT 107, NA 1. mean_result min 40, median 69, mean 69.19, max 100. attendance_rate **min -10**, median 40, mean 45.05, max 100. There is also a stray `NA's: 1` line under the id column in the PDF layout; the alignment is ambiguous.
- Table gender x study_mode: Female FT 59, PT 62; Male FT 33, PT 45. Total 199 (one study_mode NA is dropped).
- Scatter (mean_result vs attendance_rate): red line = linear regression, blue dashed line = LOESS smoother with a shaded band. Attendance values fall in vertical stripes at multiples of 10. A point at attendance -10 sits at the far left. The smoother dips and curves on the left and flattens on the right.
- Correlation matrix: mean_result vs attendance_rate r = 0.46; id has about 0 correlation with both (0.03, 0.04).
- QB.4: boxplots of mean_result by gender (Female median about 72, Male median about 63, one Male outlier dot near 93). Welch t-test: t = 5.69, df = 174.45, p = 5.4e-08, 95% CI for the difference (6.06, 12.51), means Female 72.81 vs Male 63.52.
- QB.5: `lm(mean_result ~ gender + study_mode + attendance_rate)`. Intercept 61.05. genderMale -4.71 (p = 0.006). study_modePT -0.23 (p = 0.88). attendance_rate 0.222 (p = 3e-09). Residual SE 10.54 on 196 df. R-squared 0.2775, adjusted 0.2664. F = 25.09 on 3 and 196 df, p = 8.8e-14.
  - Note: 196 df means 200 rows were used (200 - 4 coefficients). With one study_mode NA, I would expect 199 rows (195 df) and a message about one deleted observation. The paper doesn't explain this. Don't build an argument on it in the exam.
- QB.6: Residuals vs Fitted looks like a roughly random cloud around 0 in vertical stripes (fitted values cluster because the predictors are coarse), a slight dip on the right, a few labelled points (160, 110). Q-Q plot follows the line closely with a slight lift in the top-right tail.

**Templates by question type**
- *Describe the data (QB.1, 25 marks):* size (rows x columns), each variable's type and what it means, ranges and typical values, category counts and balance (122 F vs 78 M), missing values, the relationship between variables (r), and one sentence of overall context. Quote numbers.
- *Data quality problems (QB.2):* for each problem give **column, number, why it is a problem, what you'd do**. Use the categories: impossible (invalid), implausible, missing, inconsistent, duplicated.
- *Further checks (QB.3, 20 marks):* answer by **specific variable**. Examples to think through: is `id` unique and complete; are gender/study_mode labels consistent (no typos); hidden codes; `mean_result` and `attendance_rate` for impossible or suspicious values and rounding patterns; duplicated rows; units and definitions in the metadata; cross-variable logic; boxplots/z-scores for outliers; whether the sample represents the university's students; how missing values arose.
- *Interpret an analysis (QB.4):* say **what is being compared**, what the plot shows, what the test says (statistic, p-value, CI for the difference, direction), whether it is significant, how big the difference is, assumptions (Welch, Normality), and caveats (unadjusted comparison, not causal).
- *Judge an approach (QB.5):* what is the model (response, predictors, type), why is it appropriate (continuous response, mix of predictors), what the coefficients mean, which are significant, how well it fits (R-squared), and what is questionable (including a non-significant variable, handling of missing data, outlier in the data).
- *Diagnose and improve (QB.6):* read each plot (what you see, what it means), link it back to the earlier findings, and give concrete improvements.
- Always: **state assumptions, give numbers, give reasons.** Don't just list. Match your length to the marks.
