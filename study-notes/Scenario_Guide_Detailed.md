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
- Parts 1 to 6 written. Parts for Modern Data (R basics, reproducibility, FAIR, rich data), NLP, sentiment analysis, PCA and Section B templates are NOT yet in this file. They will be added as we go.
