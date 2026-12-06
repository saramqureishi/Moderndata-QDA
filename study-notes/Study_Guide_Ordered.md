# CS5802 Study Guide (read in order, first-time learner)

How this guide is built
- Chapters follow the order you learn things. Each chapter uses the same layout: **The idea in plain words, Key terms, How it works, Scenarios, Words to use in your written answer, Traps.** Later chapters use ideas from earlier ones, and I say so.
- Tags: **[SLIDES]** = from your lecture slides. **[GENERAL]** = standard knowledge, not in your repo. **[QUIZ]** = pattern from the lecturer's practice questions.
- The "Words to use" boxes are the standard statistics terms for written answers. The marking scheme itself is not in the repo, so these are the terms I would expect a marker to look for. If your lecturer gave model answers, send them and I will align the wording.

## The 4-question method for ANY exam question
1. **What are the variables, and what type is each?** (number or category, Chapter 1)
2. **What is the goal?** Describe / estimate a value (CI) / test a claim (hypothesis test) / explain one variable using others (model).
3. **Pick the tool** from the tables in the chapters.
4. **Write the answer** as: claim, evidence (quote numbers), reason ("because ..."), caveat or assumption.

## Symbols
| Symbol | Name | Meaning |
|---|---|---|
| n | sample size | number of observations in the sample |
| x̄ (x-bar) | sample mean | average of the sample (a statistic) |
| μ (mu) | population mean | true average of everyone (a parameter, unknown) |
| s | sample SD | spread of the sample values |
| σ (sigma) | population SD | true spread in the population (almost never known) |
| p̂ (p-hat) | sample proportion | e.g. 54% of 400 (a statistic) |
| p or π | population proportion | true proportion (a parameter) |
| SE | standard error | how much a statistic varies from sample to sample |
| α (alpha) | significance level | usually 0.05. Confidence level = 1 - α |
| df | degrees of freedom | for one mean, df = n - 1 |
| z*, t* | critical value / "multiplier" | scales the SE to make an interval |
| H0, H1 | null / alternative hypothesis | "nothing special" vs "something is going on" |

---------------------------------------------------------------------

# CHAPTER 1. Data and the two kinds of variable

## The idea in plain words
Data is a table. Each **row** is one thing you observed (one student). Each **column** is one fact about it (their age). Everything in statistics starts by asking: for each column, is it a **number** or a **label**?

## Key terms
- **Data frame:** the table. **Observation:** a row. **Variable (attribute):** a column. In R: `dim(DF)` gives rows and columns; `str(DF)` shows each column's type; `summary(DF)` shows ranges, counts and missing values (NAs).
- **Categorical variable:** a label.
  - **Nominal:** labels with no order (eye colour, course, drink).
  - **Ordinal:** labels with an order (satisfaction from "Very dissatisfied" to "Very satisfied").
  - **Binary:** exactly two labels (yes/no, paid/defaulted).
- **Numerical variable:** a number you can do arithmetic with.
  - **Discrete:** counts, whole steps (cups of coffee per day).
  - **Continuous:** any value in a range (weight, height, hours).
- **Dependent variable (response):** the one you want to explain. **Explanatory variables:** the ones you use to explain it.

## How to tell them apart
**The averaging test:** add two values and divide by 2. Does the result mean anything? Yes: numerical. No: categorical.
In R `str()`: `num` is a number, `Factor` is a category.

## Scenarios
| Column | Type | Why |
|---|---|---|
| Weight of diamonds in grams | numerical, continuous | averaging makes sense |
| Number of siblings | numerical, discrete | whole-number count |
| Eye colour | categorical, nominal | no order |
| Satisfaction scale | categorical, ordinal | ordered labels |
| Postal code stored as a number | categorical, nominal | a label; its average is meaningless |
| Student ID | not a quantity | it is a label. Do not average it |
| Group coded 1 and 2 | categorical, binary | the numbers are only codes |

## Words to use
"The variable is categorical (nominal) because its values are labels with no natural order, so a mean is not meaningful."

## Traps
- A number in a column does not make it numerical. Check the meaning (metadata).
- Lecture 1 lists ordinal under numerical, while your Week 2 Modern Data table treats it as separate. **Ambiguous in the slides.** Say which one you assume.

---------------------------------------------------------------------

# CHAPTER 2. Describing one variable

## The idea in plain words
Before using any test you describe what you have. For a category you count. For a number you give a **typical value** (location) and **how spread out** it is.

## Key terms
**Categorical:** frequency (count), relative frequency (proportion = count ÷ total), cumulative frequency (running total, only sensible for ordered categories).

**Numerical: location (typical value)**
- **Mean** = sum ÷ n. Pulled by extreme values.
- **Median** = middle of the sorted values. Not pulled by extremes.
- **Mode** = the most frequent value.

**Numerical: spread**
- **Range** = max − min. **Quartiles:** Q1 = the value with 25% below it, Q3 with 75% below it. **IQR** = Q3 − Q1 (the spread of the middle 50%).
- **Standard deviation (SD)** = typical distance of values from the mean, in the same units as the data. **Variance** = SD², in squared units.

## How to work them out
Worked data: 4, 7, 2, 5, 6, 2.
- Sorted: 2, 2, 4, 5, 6, 7. Mean = 26/6 = 4.333. Median = (4 + 5)/2 = 4.5. Mode = 2. Range = 7 − 2 = 5.
- **Quartile position (R's method):** position = 1 + (k/100) × (n − 1). It is a **rank**, not a value. Look up the values at the neighbouring ranks and interpolate. For the 75th percentile: 1 + 0.75 × 5 = 4.75, between rank 4 (value 5) and rank 5 (value 6), so Q3 = 5.75. Q1: position 2.25, between 2 and 4, so Q1 = 2.5. IQR = 3.25. (Other textbooks use slightly different quartile methods.)
- **SD in 5 steps:** (1) distance of each value from the mean, (2) square them (otherwise they cancel to 0), (3) add them up, (4) divide by **n − 1** (this is the variance), (5) square-root (back to the original units).
  Check with 20, 40, 60: mean 40. Distances −20, 0, 20. Squares 400, 0, 400. Sum 800. ÷2 = 400. √ = **20**. And 10, 20, 30 gives 10.
- **Changing the data:** add a constant c to every value: mean + c, **SD unchanged**. Multiply every value by k: mean × k, SD × |k| [GENERAL].
- **z-score** = (value − mean) ÷ SD = how many SDs from the mean. Mean 70, SD 8, score 86: z = 2.

## Skew (shape)
Skew is named after the **tail side**. The mean is pulled toward the tail.
- **Right-skewed:** a few very high values (salaries, waiting times). Mean > median.
- **Left-skewed:** a few very low values (an easy exam). Mean < median.
- Skewed or extreme values: summarise with **median and IQR**. Roughly symmetric: **mean and SD**.

## Boxplot
Line = median. Box = Q1 to Q3. Whiskers. Dots = outliers (beyond 1.5 × IQR from the box). Upper fence = Q3 + 1.5 × IQR. Example: Q1 = 68, Q3 = 84, IQR = 16, upper fence = 84 + 24 = 108. A **histogram** has touching bars (continuous data). A **bar chart** has gaps (categories).

## Scenarios
| Situation | Use |
|---|---|
| Eye colour | frequency table, bar chart |
| Income (right-skewed) | median and IQR |
| Symmetric data | mean and SD |
| Compare spread of two sets | SD or IQR |
| "Which is a measure of location?" | mean, median, mode (NOT SD, IQR, range) |

## Words to use
- "The distribution is right-skewed, so the mean is larger than the median. The median and IQR are the more appropriate summaries."
- "The standard deviation is in the same units as the data, which is why it is easier to interpret than the variance."

## Traps
- Quartile **position** is not the **value**.
- SD: divide by n − 1, not n. Use distances from the **mean**, not between neighbouring values.
- Left skew means mean < median (not the other way round).
- Adding a constant does not change the SD.
- Mean imputation (filling gaps with the mean) keeps the mean, shrinks the spread and can create impossible values (1.5 children).

---------------------------------------------------------------------

# CHAPTER 3. Which plot and which summary? (every combination)

## The idea
The plot depends only on the variable types from Chapter 1.

| Variables | Graph | Summary | Do NOT use |
|---|---|---|---|
| 1 categorical | bar chart (pie acceptable) | frequency table, proportions | histogram, boxplot, mean, SD |
| 1 ordinal | bar chart in order | frequency, cumulative frequency | histogram, mean |
| 1 continuous | histogram, boxplot | mean/median, SD/IQR, range | pie chart, bar chart |
| 1 discrete (counts) | bar chart or histogram | mean/median, SD | pie chart |
| numerical split by a category (hours by course) | side-by-side boxplots, or one histogram per group | mean/median per group | one pie chart; a bar chart of IDs; a bar chart of counts per course |
| 2 numerical | scatter plot | correlation r | boxplot, pie chart |
| 2 categorical | table of counts, grouped or stacked bar chart | counts, proportions | scatter plot |
| numerical over time [GENERAL] | line plot | trend | pie chart |

## Scenarios from the practice questions [QUIZ]
- Diamond weight in grams: histogram and boxplot. NOT pie chart or bar chart. Location: mean and median. NOT SD or IQR (those are spread).
- Eye colour: tabulate the data (frequency table).
- Study hours by course (3 courses): side-by-side boxplots, or a histogram per course. A bar chart of the number of students per course shows counts, not hours.
- Café drinks (tea, coffee, hot chocolate, other): frequency table, proportion, bar chart. NOT mean, NOT boxplot.
- Iris: sepal width (numeric) gets a histogram; species (category) gets a bar or pie chart. A scatter plot needs two numeric variables, so "scatter of species and sepal length" is wrong.

## Words to use
"Hours is a continuous numerical variable and course is categorical, so side-by-side boxplots show the distribution of hours for each course."

## Good-graph rules [GENERAL, week 7 not in repo]
Label axes with units, honest scales, show uncertainty, don't join unordered categories with a line.

---------------------------------------------------------------------

# CHAPTER 4. Samples, populations and estimates

## The idea in plain words
You almost never measure everyone. You measure a **sample** and use it to say something about the **population**. Think of tasting one spoonful of soup to judge the whole pot.

## Key terms
- **Population:** the whole group you care about. **Sample:** the part you measured.
- **Parameter:** the true value for the population. Fixed and unknown (μ, p). Clue words: "true", "real", "all".
- **Statistic (estimate):** a value calculated from the sample (x̄, p̂). It changes from sample to sample.
- **Confidence level:** how reliable the *method* is (90%, 95%, 99%). Chosen by you. Not calculated from data.
- **Inference:** using a sample to say something about a population.
- **Random sample:** every member has a chance of being picked.
- **Voluntary response bias** [GENERAL]: people choose themselves (an open web poll). They are usually not typical. A big biased sample is still biased: **size does not fix bias**.

## Why samples vary (gumball machine) [SLIDES]
Each handful of 10 sweets gives a different number of red. The estimate is never exactly the truth, so we must measure the uncertainty.

## Scenarios
| Statement | Answer |
|---|---|
| 54% of 400 surveyed voters | statistic (p̂) |
| Real % among all 2 million voters | parameter |
| 6.8 hours mean sleep from a survey of 50 | statistic |
| "True average sleep of all students" | parameter |
| The "95%" in a 95% CI | confidence level |

## Words to use
"A statistic is calculated from a sample and used to estimate the population parameter. The confidence level is chosen by the analyst and describes the reliability of the method."

## Traps
- A sample percentage is not a confidence level.
- Voluntary poll: the flaw is **bias** (self-selection), not size.
- 400 random voters out of 2 million is plenty. The population size barely matters.

---------------------------------------------------------------------

# CHAPTER 5. Standard error: how much does an average wobble?

## The idea in plain words
Two different samples give two different means. **Standard error (SE)** measures how much a sample mean wobbles from sample to sample. More data means less wobble.

## Key terms and formulas
- **SD** = how spread out individual values are. **SE** = how much the *sample mean* wobbles. They are different things.
- **SE of a mean = s ÷ √n.** Take the square root of n first, then divide. (Never divide by n.)
- **SE of a proportion = √( p̂(1 − p̂) ÷ n ).**
- The word "standard error" is [GENERAL]. Your slides show only the formula inside the CI.

## Worked example, s = 10
| n | √n | SE |
|---|---|---|
| 4 | 2 | 5 |
| 16 | 4 | 2.5 |
| 100 | 10 | 1 |
Height example [SLIDES]: s = 4.9, n = 30. √30 = 5.48. SE = 4.9 ÷ 5.48 = **0.89**.

## The √n rule
- Multiply n by **4**: SE halves. Multiply n by 9: SE a third. Doubling n only divides SE by 1.41.
- Margin of error = multiplier × SE, so it behaves the same way.
- To **halve** the margin of error you need **4 times** the sample (n = 100 → 400).
- The spread of the data (s) does not shrink as n grows. The SE does.

## Words to use
"The standard error is s over the square root of n, so quadrupling the sample size halves the standard error and therefore halves the margin of error."

## Traps
- Dividing by n instead of √n. (5 ÷ 30 = 0.16 is wrong; the SE is 4.9 ÷ √30 = 0.89.)
- "Double the sample to halve the error" is wrong (you need ×4).
- The difference between sample mean and the claim (148 − 143 = 5) is **not** the SE.

---------------------------------------------------------------------

# CHAPTER 6. Confidence intervals

## The idea in plain words
Instead of a single guess ("the mean is 6.8"), give a **range of plausible values** for the parameter. Like guessing an age: "between 30 and 40" is safer than "35", but says less.

## Key terms
- **Confidence interval (CI):** a range of plausible values for the **parameter**, built from the sample.
- **Margin of error (MoE)** = multiplier × SE. **Width** = 2 × MoE. **Centre** = the sample estimate.
- **Multiplier (critical value):** z* (1.96 for 95%) or t*.

## The formulas [SLIDES]
- **Mean:** x̄ ± multiplier × s/√n.
- **Proportion:** p̂ ± 1.96 × √( p̂(1 − p̂)/n ). Valid for large samples (np > 5).
- The centre is the sample mean: (lower + upper) ÷ 2 = mean, (upper − lower) ÷ 2 = MoE. CI (6.2, 7.4): mean 6.8, MoE 0.6.

## z or t? (for a mean)
| Situation | Use |
|---|---|
| Large sample (n ≥ 30) | z (1.96 for 95%). t is nearly identical |
| Small sample (n < 30), s estimated from the sample | **t**, df = n − 1 |
| Proportion | z (normal approximation) |
| Small sample, clearly not Normal | bootstrap |
| σ known (rare) | z |
- **Why t:** we use s, which is only an estimate of σ. With little data it is shaky, so t is a more cautious (larger) multiplier. t has heavier tails than the normal [GENERAL explanation]. So t* > z* and the interval is **wider**. As n grows t* shrinks to 1.96.
- R: `qnorm(0.975)` = 1.96; `qt(0.975, df)`; `t.test(x)` gives a CI for a mean; `prop.test(count, n)` for a proportion.
- [SLIDES] numbers: n = 30, x̄ = 30.969, s = 18.36: z gives (24.4, 37.5), t (df 29, t* = 2.05) gives (24.1, 37.8). Rivets: n = 12, x̄ = 4.1375, s = 0.344, t* = 2.20 (df 11), CI = (3.92, 4.36).
- Ambiguity: the slides say "t when n < 30". Many textbooks say "use t whenever σ is unknown". Both agree for small n.

## What makes the interval wider or narrower (every case)
Width = 2 × multiplier × s ÷ √n. Change one thing, keep the rest the same.

| Change | Effect | Reason |
|---|---|---|
| Higher confidence (95% → 99%) | **wider** | bigger multiplier |
| Lower confidence (95% → 90%) | **narrower** | smaller multiplier |
| Bigger n | **narrower** | SE smaller |
| Smaller n | **wider** | SE bigger (and t is bigger) |
| Bigger s (more variable data) | **wider** | SE bigger |
| Smaller s | **narrower** | SE smaller |
| t instead of z | **wider** | bigger multiplier |
| 4× the data | half as wide | √4 = 2 |
| Nothing changes | same | |
| Bigger n AND higher confidence | cannot tell without numbers | opposite effects |
- The **centre does not move** when you change the confidence level.
- Baseline: x̄ = 240, s = 16, n = 64, 95%: SE = 2, MoE = 3.92, CI (236.08, 243.92). 90%: ±3.29. 99%: ±5.15 [multipliers 1.645 and 2.576 are GENERAL]. n = 256: ±1.96. s = 32: ±7.84.
- Widest: 99% + small n + variable data. Narrowest: 90% + big n + low variability. A narrow and very confident interval needs lots of data.

## What "95%" means
- Correct: "If we repeated the sampling many times, about 95% of the intervals built this way would contain the true parameter." (Slides' informal version: "we are 95% confident the true value lies in the interval".)
- Wrong: "95% of the people lie in the interval" (CI is about the mean, not individuals). "95% chance the sample mean is in it" (it is the centre, always inside). "The true value is exactly the sample value."
- A true proportion does exist. It is unknown. The CI is our way of trying to capture it.
- A CI is about the **population**, never just the sample.

## Using a CI to check a claim
Claimed value **inside** the 95% CI: consistent with the data, we cannot rule it out. **Outside**: evidence against the claim. Claim 50, CI (44.2, 48.6): 50 is outside, so evidence against. "Close to" does not count.

## Bootstrap [SLIDES]
When data are not Normal: resample with replacement (same size), compute the statistic, repeat about 1000 times, take the 2.5th and 97.5th percentiles as a 95% CI. Non-parametric = no distribution assumed.

## When to use a CI vs a test [QUIZ]
A CI estimates a **range of plausible values**. A test checks a **specific claim**. They agree (Chapter 7).

## Words to use
- "We are 95% confident that the true population mean lies between 28.4 and 33.6 minutes."
- "The confidence level of 95% means that, if the sampling were repeated many times, about 95% of the intervals constructed in this way would contain the true population mean."
- "The interval is narrower because a larger sample reduces the standard error."
- "The interval is wider because a higher confidence level requires a larger critical value."
- "Since 50 lies outside the 95% confidence interval, the data provide evidence against the claim."

## Traps
- Higher confidence is wider (not narrower). t is wider (not narrower).
- A CI that includes the claim does not prove the claim.
- Choosing "the CI shows the sample proportion is between a and b". The sample proportion is already known, and the CI is about the population.

---------------------------------------------------------------------

# CHAPTER 7. Hypothesis tests and p-values

## The idea in plain words
A test asks: "if nothing special were going on, would my sample look this strange?" Like a court case: the claim is innocent until the evidence is too strong to believe it.

## Key terms
- **Null hypothesis (H0):** the claim or "nothing special" statement. It always contains "=".
- **Alternative hypothesis (H1):** what you suspect instead.
- **Test statistic** = (estimate − H0 value) ÷ SE = how many SEs the sample is from the claim.
- **p-value:** the probability of a result at least as extreme as yours, **if H0 were true**.
- **α (significance level):** the cut-off, usually 0.05 (1 chance in 20).
- **Reject H0:** the evidence is strong enough against H0. **Do not reject:** not enough evidence against it.

## The 4 steps [SLIDES]
1. State H0 and H1. 2. Compute the test statistic. 3. Find the p-value. 4. Compare with α.
Height example: claim 143, sample mean 148, s = 4.9, n = 30. SE = 0.89. Test statistic = 5 ÷ 0.89 = 5.6. p ≈ 0.0001 ≤ 0.05, reject H0.

## Writing H0 and H1
- H0 holds the **old or claimed value** with "=". H1 holds your suspicion. Both are about the **population** (μ, p), never about x̄ or p̂.
- "Is it different?" → two-sided. H0: p = 0.35, H1: p ≠ 0.35.
- "Did it increase?" → H1: p > 0.35. "Is it lighter than 0.5 kg?" → H0: μ = 0.5, H1: μ < 0.5.
- [QUIZ] phone company at 35%, new sample 45%: H0: p = 0.35, H1: p > 0.35. The 0.45 is only the sample result.
- Without a claim (only "mean 142, SD 10") you cannot write H0 and H1.
- For two groups H0 is "difference = 0". For one mean against a value it is that value (not 0).

## Reading the p-value
- Far from the claim → big test statistic → **small p** → reject. Close → test statistic near 0 → big p → do not reject. Only the size matters, not the sign.
- Coin: 10 heads in a row from a fair coin is about 1 in 1000. That surprise makes you doubt "fair".

| p-value | α = 0.05 | α = 0.01 |
|---|---|---|
| 0.0001 | reject | reject |
| 0.01 | reject | reject |
| 0.0252 | reject | do **not** reject |
| 0.03 | reject | do **not** reject |
| 0.09 | do not reject | do not reject |
| 0.30 | do not reject | do not reject |

**Correct statements**
- "If H0 is true, there is a 3% probability of a result this extreme or more." (p = 0.03)
- "p ≤ 0.05, so we reject H0: there is evidence that the true value differs from the claim."
- "p > 0.05, so we do not reject H0: there is insufficient evidence against it."
**Wrong statements**
- "3% chance H0 is true." "97% chance H1 is true." "Not rejecting proves H0."
- "p is the probability the true mean is 3.8." "The test shows the data are Normal." "p tells us the effect size."

## CI and the test agree (two-sided)
| H0 value | In the 95% CI? | p | Decision |
|---|---|---|---|
| claimed value (or 0 for a difference) | inside | > 0.05 | do not reject |
| same | outside | < 0.05 | reject |
Example: CI (3.10, 4.50), claim 3.0, p = 0.0252. 3.0 is outside and p < 0.05, so reject at 5%. At α = 0.01 you do not reject, because 0.0252 > 0.01.

## Reading t.test output line by line
```
One Sample t-test
t = 2.31, df = 49, p-value = 0.0252
alternative hypothesis: true mean is not equal to 3
95 percent confidence interval: 3.10  4.50
mean of x: 3.8
```
t = test statistic (2.31 SEs from 3). df = n − 1 = 49, so n = 50. The "alternative hypothesis" line gives the H0 value. The CI is for the true mean. 3.8 is the sample mean (the centre: (3.10 + 4.50)/2). A **non-whole df** (e.g. 174.45) means Welch's two-sample test.

## Which test? (full picker) [SLIDES]
| Data and question | Test / R function |
|---|---|
| One mean against a claim, or CI for a mean | one-sample `t.test(x, mu = claim)` |
| One proportion, or CI for a proportion | `prop.test(count, n)` |
| Two means, **different** people in each group | two-sample (independent) `t.test(x, y)` |
| Two means, **same** people twice (before/after) | paired t-test |
| Three or more group means | ANOVA (Chapter 10), not many t-tests |
| Is the data Normal? | `shapiro.test` (p < 0.05 = NOT Normal), Q-Q plot |
| Are two variances equal? | `var.test` |
| Two groups, not Normal | Wilcoxon rank-sum |
| Two categorical variables | chi-squared / Fisher (Chapter 8) |
| Two numerical variables | correlation / regression (Chapter 9) |
- `prop.test` is for a categorical/binary variable (proportion). `t.test` is for a numerical variable (mean). `shapiro.test` checks Normality and does not make a CI.
- Pasta packets labelled 0.5 kg, n = 30, "lighter than 0.5 kg?": `t.test`. Tea vs coffee preference, CI for the proportion: `prop.test`. [QUIZ]

## Significant is not the same as important
- p-value: is an effect detectable? **Effect size:** how big is it? (Cohen's d for two means, r for correlation, odds ratio for categories.) Gardens: p = 0.0011, CI (−3.08, −0.92), d = −1.73 (large).
- Very large sample, p < 0.001, d = 0.05: "statistically significant, but may not be practically meaningful". It is not an error. [QUIZ]
- Type I and Type II errors are marked **not assessed** in your slides.

## Words to use
- "We reject the null hypothesis at the 5% significance level; there is statistically significant evidence that ..."
- "We fail to reject the null hypothesis; there is insufficient evidence that ... This does not prove the null hypothesis is true."
- "The result is statistically significant but the effect size is small, so it may not be practically important."
- "The 95% confidence interval for the difference does not contain 0, which agrees with p < 0.05."
- "We assume the observations are independent and the data are approximately Normal (or n is large)."

## Traps
- "Far from the claim means do not reject." It is the reverse.
- Comparing p with the wrong α (0.0252 vs 0.01).
- "Do not reject" is not "H0 is true". p is not P(H0 true).
- Writing the sample value in H0.
- A single t-test for three groups is wrong (needs ANOVA).

---------------------------------------------------------------------

# CHAPTER 8. Count data: two categorical variables

## The idea in plain words
When both variables are categories, you have **counts** in a table. The question is: do the two variables go together (are they associated), or are they unrelated (independent)?

## Key terms
- **Contingency table:** counts for each combination of categories.
- **H0:** the two variables are **independent** (not associated). **H1:** associated.
- **Expected count (E)** for a cell = (row total × column total) ÷ grand total. It is the count you would see if H0 were true.
- **Chi-squared statistic** = sum of (O − E)² ÷ E over all cells. Big when the observed counts are far from the expected ones.
- **df** = (rows − 1) × (columns − 1). A 2 × 2 table has df = 1. A 3 × 2 table has df = 2.
- **Fisher's exact test:** for small counts.
- **Odds ratio** (1 = no association) and **Cramér's V** (0 to 1): the size of the association [SLIDES].

## How it works
`chisq.test(table)`. R applies **Yates' continuity correction** to 2 × 2 tables (shown in the output title). **If any expected count is below 5, use Fisher's exact test** (`fisher.test`). Otherwise chi-squared is fine.

## Worked example [QUIZ]
| | Campaign A | Campaign B | Total |
|---|---|---|---|
| Upgraded | 17 | 35 | 52 |
| Did not | 57 | 62 | 119 |
| Total | 74 | 97 | 171 |
E(A, upgraded) = 52 × 74 ÷ 171 = 22.5. Others: 51.5, 29.5, 67.5. All above 5, so chi-squared is fine. Output: X-squared = 2.8176, df = 1, p = 0.093 > 0.05. Do not reject H0: no significant evidence of an association. (Sample rates: A 23%, B 36%, a visible difference that is not statistically significant.)

## Scenarios
| Situation | Answer |
|---|---|
| Course (3) × drink (2), X² = 9.21, df = 2, p = 0.01 | df = (3−1)(2−1) = 2. p ≤ 0.05: evidence of association at α = 0.05 |
| Attendance (yes/no) × pass (yes/no), n = 120 | 2 × 2 table, chi-squared test of independence, H0: independent |
| Any expected count < 5 | Fisher's exact |
| Mean of a numeric variable across 2 groups | t-test, not chi-squared |
| Percentages reported but never tested (antibiotics example) | descriptive numbers are not a test |

## Words to use
- "H0: the two variables are independent. As p = 0.01 is below 0.05 we reject H0: there is evidence of an association between course and preferred beverage."
- "p > 0.05, so there is no evidence of an association." (Not "proved independent".)
- "The test shows an association, not causation, and does not tell us how large it is."

## Traps
- t-test or ANOVA for two categorical variables.
- "Not significant means independent." Write "no evidence of association".
- If a quiz offers "the variables were independent" as the closest to H0, it is overstated. Choose by elimination and ask your lecturer.
- The p-value is not the probability that the variables are independent.
- [SLIDES, optional] McNemar's test for paired categories. Bonferroni (divide α by the number of tests). Simpson's paradox (an association can reverse when you split by a third variable).

---------------------------------------------------------------------

# CHAPTER 9. Correlation and simple regression

## The idea in plain words
For two **numerical** variables: do they move together, and by how much? **Correlation** gives the strength. **Regression** gives the line.

## Key terms
- **Correlation r:** between −1 and 1. 0 = no **linear** association. ±1 = perfect line. `cor()` gives r; `cor.test()` adds a p-value (H0: ρ = 0). If data are not Normal: Spearman (ranks).
- **Regression line:** y = a + b·x. **a** = intercept (y when x = 0). **b** = slope (change in y per +1 in x).
- **Residual** = observed − fitted. **Least squares** = the line that minimises the sum of squared residuals.
- **R-squared** = share of the variation in y explained (0.6062 = 60.6%). **Adjusted R-squared** penalises extra variables. **Residual standard error** = typical size of a residual, in y units.

## How to use it
- **Change in y = slope × change in x.** Check the units (mm vs cm).
- **Predicted y at a given x** = a + b·x. This is different from the change in the prediction.
- Cars example: distance = −17.63 + 3.90 × speed. At speed 21: −17.63 + 81.9 = 64.2.
- Coefficient p-value tests "this coefficient = 0". Small p = that variable is related to y.
- F-test p-value: does the whole model explain more than nothing?
- **Always plot first** (scatter plot): direction, shape, outliers, changing spread. Anscombe's quartet shows four very different datasets with the same r and the same line.
- Correlation is not causation.

## The four diagnostic plots (`plot(model)`)
1. **Residuals vs Fitted:** random cloud around 0 = good. A funnel = unequal variance. A curve = wrong form.
2. **Normal Q-Q:** points on the diagonal = Normal residuals. S or banana shape = not Normal.
3. **Scale-Location:** flat band = constant variance. A triangle = non-constant variance.
4. **Residuals vs Leverage** (Cook's distance): finds influential points.
Assumptions: linear relationship, independent errors, constant variance, Normal errors. Fixes: log(y) (not if y has zeros or negatives), polynomial terms, other models.
A high R-squared and a significant slope are not enough. Check the plots.

## Words to use
- "For each additional unit of x, y increases by b on average."
- "The model explains 60.6% of the variation in y."
- "The residuals are randomly scattered around zero, so the linear model is reasonable." / "The funnel shape suggests non-constant variance."
- "The relationship is positive and moderate (r = 0.46) but correlation does not imply causation."

## Traps
- Confusing "predicted value" with "change in prediction".
- A p-value like 3.4e-12 is a p-value, not a correlation.
- Reading R² 0.6062 as 6% or 54%.

---------------------------------------------------------------------

# CHAPTER 10. Linear models with categories (ANOVA, ANCOVA) and ablation

## The idea in plain words
One tool, `lm(y ~ ...)`, handles all of these. What changes is the type of the explanatory variables.

| Explanatory variables | Name | R |
|---|---|---|
| one numerical | regression | `lm(y ~ x)` |
| categorical only | **ANOVA** | `lm(y ~ f)` |
| numerical + categorical | **ANCOVA** | `lm(y ~ x + f)` |

## Key terms
- **ANOVA:** tests whether group means differ. H0: "there is no difference in the mean across all groups". Use it for **three or more groups** (never a single t-test).
- **Dummy variables:** a category enters the model as 0/1 columns. The **first level is the reference**. Each coefficient is the difference from the reference group. (Ozone gardens: intercept = mean of garden A, `gardenB` = B − A.)
- For 2 groups, `t.test(var.equal = TRUE)`, `lm` and `aov` give the same answer (t² = F).
- `lm(y ~ x + z)`: one slope, a different intercept per level. `lm(y ~ x * z)`: also a different slope per level (**interaction** = the effect of one variable depends on another).
- **Ablation study:** switch off components and compare scores. It is a linear model with on/off factors. Compare nested models with `anova(reduced, full)`. Absence of evidence is not evidence of absence. Adding a covariate (task difficulty) raised R² from 0.26 to 0.73 and shrank the standard errors. One-factor-at-a-time ablation misses interactions.

## Scenarios [QUIZ]
- Caffeine for 30 students on each of 3 courses: `lm(caffeine ~ course)` = one-way ANOVA. The output compares each course with a reference course. A chi-squared test is wrong (caffeine is numeric). A categorical variable does not stop us using a linear model.
- Exam score by course adjusting for GPA: `lm(score ~ course + GPA)` (one categorical + one numerical). To test whether course helps, compare the model with and without course. `chisq.test(course, score)` is wrong (score is numeric). GPA must not be removed because it is a number.
- Apples by fertiliser A/B/C: boxplots are suitable, ANOVA tests "no difference in the mean weight across all fertilisers", one t-test is **not** enough.

## Words to use
"We use a linear model because the response is numerical. The categorical variable is entered as dummy variables relative to the reference level. Adjusting for GPA, course ... "

## Traps
- A single t-test for three groups.
- Forgetting which level is the reference.
- Concluding "no effect" from a non-significant result (absence of evidence is not evidence of absence).

---------------------------------------------------------------------

# CHAPTER 11. Multiple regression, model building, data quality

## The idea in plain words
Use several explanatory variables at once: Y = b0 + b1·X1 + ... + bk·Xk. Each coefficient is the effect of that variable **holding the others fixed**.

## Reading a summary(lm) [QUIZ: ozone]
```
ozone ~ rad + temp + wind
rad   0.0598  p 0.011 *
temp  1.6512  p 2.4e-09 ***
wind -3.3376  p 1.5e-06 ***
Residual standard error: 21.17 on 107 df
Multiple R-squared: 0.6062   Adjusted R-squared: 0.5952
F-statistic: 54.91 on 3 and 107 DF, p-value < 2.2e-16
```
- Sign = direction. temp +1.65: positive effect. wind −3.34: negative. All three are significant (p < 0.05).
- R² = 60.6%, not 54%. F-test p < 2.2e-16: the model is significant. n = 107 + 4 = 111 rows.

## Model building [SLIDES]
- **Parsimony (Occam's razor):** simpler is better, all else equal.
- **Minimal adequate model:** start from a justified maximal model. Remove non-significant interactions, then non-linear terms, then variables, one at a time, if the fit does not get significantly worse. `step()` does this using **AIC = deviance + 2p** (lower is better).
- **Multicollinearity:** highly correlated predictors make each one's role hard to interpret. Detect with correlations, pair plots or `vif()`: 1 = none, 1 to 5 moderate, above 5 potentially high. Remedy: keep one predictor.
- Transformations: log(y) when variance rises with the fitted values; polynomial terms for curvature.

## Data quality [SLIDES, plus GENERAL for imputation]
- Look for **invalid** (impossible), **implausible**, **missing**, **duplicated**, **inconsistent** data.
- Actions: ignore, replace with NA, delete, correct, impute. Justify and document the choice. Keep the original columns.
- Hidden NAs (99, −999). Ask the data owner. Don't delete values that go against your theory. Missingness can itself be informative.
- Clinical trial example: age 12 to 99 with many 99s = suspect system default. "nwp" vs "NWPH" = standardise spelling.
- **Mean imputation:** keeps the mean, shrinks the spread, weakens correlations, can create impossible values [GENERAL for the extras]. Alternatives: median, regression, multiple imputation, or leave as NA and report.
- Outliers [GENERAL]: z-score, boxplot rule (1.5 × IQR). ANOVA is not an outlier method. Unusual can be real. Impossible is an error.

## Words to use
- "temp has a positive effect on ozone: each 1-unit increase in temp is associated with a 1.65-unit increase in ozone, holding rad and wind constant (p < 0.001)."
- "The model is significant overall (F-test p < 0.05) and explains 60.6% of the variance."
- "To follow parsimony we remove non-significant terms one at a time and compare models using AIC."

---------------------------------------------------------------------

# CHAPTER 12. Logistic regression and choosing a model

## The idea in plain words
When the thing you explain has only **two outcomes** (yes/no), a straight line is wrong: it can predict a probability below 0 or above 1. Logistic regression models the **log-odds** instead.

## Key terms
- **Odds** = P ÷ (1 − P). Odds of 3 means P = 0.75 [GENERAL]. **Logit** = log of the odds.
- Model: logit(P(Y = 1)) = b0 + b1·x1 + ... In R: `glm(y ~ x, family = binomial)`. **GLM** = random component (binomial) + systematic component (linear predictor) + link function (logit).
- A coefficient = the change in the **log-odds** per +1 in x (or per level versus the reference). Output has a z value (not t).
- **Odds ratio = exp(coefficient)** (`exp(coef(model))`). OR = 1: no effect. OR > 1: odds go up. **OR < 1: odds go down.**

## Examples [SLIDES]
- Trash-ball: distance coefficient −0.8667 (p = 5.8e-09), OR 0.42, so odds of making a shot fall as distance rises. Orientation (p = 0.124) and hand (p = 0.131) not significant.
- Infection: weight coefficient −0.238 (p = 0.0002), OR 0.79 (95% CI 0.69 to 0.89), so the odds of infection fall about 21% per unit of weight. Age (p = 0.107) is not significant. [GENERAL] An OR's CI is compared with **1**, not 0.

## Which model? (the picker) [SLIDES, QUIZ]
| Dependent variable | Explanatory | Model |
|---|---|---|
| Numerical | numerical | linear / multiple regression |
| Numerical | categorical only | ANOVA (linear model) |
| Numerical | mix | ANCOVA / linear model |
| **Binary** (two categories) | anything | **logistic regression** |
| Two categorical variables only | none | chi-squared / Fisher |
- Name the dependent variable first, then check **its** type.
- Loan status (paid/defaulted): logistic. Blood pressure (a number) with age, treatment, weight: **linear regression**. A categorical *explanatory* variable never forces logistic. A grade out of 100 is continuous, so linear, not logistic.
- Diagnostics differ from linear models (look for outliers). With enough data, hold out a test set.

## Words to use
- "The response is binary, so we use logistic regression."
- "The odds ratio of 0.79 means that each extra unit of weight multiplies the odds of infection by 0.79, a 21% decrease."
- "Linear regression is unsuitable because it can predict probabilities outside 0 and 1."

## Traps
- "The probability goes up by 0.42" (the OR multiplies the **odds**).
- A negative coefficient is a decrease. OR < 1 is a decrease.
- Interpreting the intercept's OR. Mixing up z (glm) and t (lm).

---------------------------------------------------------------------

# CHAPTER 13. Modern Data (CS5702): rich data, reproducibility, R

## Rich data [SLIDES W2]
- **4 Vs:** Volume, Variety, Velocity, Veracity (quality and trustworthiness).
- Data kinds: structured vs unstructured, temporal vs spatial, human vs machine, static vs streaming, public vs private.
- A **database** is a collection of tables. Join them into one rectangular data frame. R connects through DBI/RSQLite and SQL.
- R holds data in RAM (need about 2× the raw size). Solutions for big data: `bigmemory`, `ff`, `data.table`, parallel computing. This module focuses on small, in-memory data.

## Engineering or hacking [SLIDES W3]
- NHS COVID case: results stored in an old `.xls` file with a row limit (about 65K). Cases past the limit were dropped silently. Lesson: tools have limits, check them.
- **Reproducible** = same data and same code give the same result. **Replicable** = new data gives similar findings.
- **FAIR:** Findable, Accessible, Interoperable, Reusable.
- **Metadata** = data about data (meaning, units, valid ranges, date format). Without it you get "mystery data sets".
- Good code: readable names, comments, layout, **user-defined functions** (reuse and change in one place). A function has a name, arguments, a body and a return value.
- `install.packages()` once, `library()` every session. Keep raw data read-only. Use RStudio projects. Consider GitHub.
- Generative AI writes plausible code that can be wrong: you need enough understanding to check it.

## R basics to recognise
`str()` (what kind of box each column is), `summary()` (what is inside), `dim()`, `head()`, `$` selects a column, `na.omit()` deletes rows with NAs, `read.csv()` / `write.csv()`, `function(x, y) { x * y }`.

## Words to use
"Metadata documents the meaning, units and valid values of each variable, making the data reusable (the R in FAIR) and the analysis reproducible."

---------------------------------------------------------------------

# CHAPTER 14. NLP and text [SLIDES: the CS5702 "Lecture 7" file]

## The idea in plain words
Computers need numbers. NLP turns messy text into structured numbers.

## Key terms
- **Corpus** = a collection of texts. **Document** = one text. **Token** = a unit, usually a word.
- **Pipeline:** (1) pre-processing (lower case, punctuation, stop words, stemming/lemmatisation), (2) **tokenisation**, (3) **vectorisation** (one-hot, TF, TF-IDF, embeddings), (4) modelling.
- **N-gram** = N neighbouring tokens. X words give X − (N − 1) n-grams (6 words: 5 bigrams, 4 trigrams). A bigram model predicts the next word from the previous one.
- **Stop words:** common filler words (is, of, the). Adapt the list to your topic.
- **Stemming** chops endings by rules (fast, may give non-words: studies → studi). **Lemmatisation** gives the dictionary form (went → go, mice → mouse).
- **Regex:** a pattern for text (`[0-9]+` = one or more digits). **NER:** named entity recognition.
- Supervised text classification: labelled examples, train/test split (e.g. 70/30), evaluate on unseen data. **Regression** predicts a number; **classification** predicts a class.
- tidytext in R: `unnest_tokens` (one token per row, lower-cased), `anti_join(stop_words)`, `count(word, sort = TRUE)`.
- Word clouds give a quick first impression, but sizes are hard to compare. Bar charts show exact counts. Sentence tokenisers can split wrongly on abbreviations ("DR.") and emails.
- LLMs use the same ideas at huge scale (tokenisation, embeddings, attention).

## Words to use
"Lemmatisation returns the dictionary form (e.g. went to go), while stemming only trims the ending, so it can produce non-words."

---------------------------------------------------------------------

# CHAPTER 15. General-knowledge topics (NOT in your repo, so treat with care)
- **Sentiment analysis:** scores text as positive/negative/neutral, usually using a lexicon (a word list with scores) or a model. Weak on negation ("not good"), sarcasm and context.
- **PCA:** combines many correlated variables into a few uncorrelated **components** that keep most of the variance. Use the proportion of variance explained (scree plot) to choose how many. **Autoencoders** do a non-linear version with a neural network.
- Your course has not covered Week 5 (quality, imputation), Week 7 (presenting data), Week 9 (sentiment) and Week 10 (PCA) per your own report, so check Brightspace when they are released.

---------------------------------------------------------------------

# CHAPTER 16. Section B: the written data-analysis question

Always: **state assumptions, quote numbers, give reasons**. Match the length to the marks. No code and no new calculations.
- **Describe the data:** rows and columns, each variable's type and meaning, ranges and typical values, category counts and balance, missing values, relationships (r), one sentence of overall context.
- **Data quality problems:** for each: **which column, how many, why it is a problem, what you would do**. Categories: impossible, implausible, missing, inconsistent, duplicated.
- **Further checks:** by variable (is id unique, labels consistent, hidden codes, suspicious values, duplicates, units in the metadata, outliers, is the sample representative, why values are missing).
- **Interpret a test (Welch t-test):** what is compared, what the plot shows, the statistic, p-value and CI (direction), significant or not, how big, assumptions (independent groups, roughly Normal), caveats (not causal, not adjusted).
- **Judge a model (lm):** response and predictors, why the model type is appropriate, what each coefficient means (sign, size, p-value), fit (R²), what is questionable.
- **Diagnostics:** for each plot say what you see, what it means, and how to improve it.
- **Which analysis for a new question:** name variables and types, then the model or test, then assumptions.

---------------------------------------------------------------------

# CHAPTER 17. TRAP BANK (situation → slip → check → correct)
1. Number computed from a sample → called a confidence level → "was it calculated from the sample?" → statistic.
2. SE → divided by n → square-root n first → s/√n.
3. Halve the margin → "double n" → ×4.
4. 95% CI statement → picks one about the sample mean or the people → choose the repeated-sampling statement about the population.
5. "True proportion cannot exist" → it exists but is unknown.
6. "Select ALL" → stopped at one → check every option.
7. Technically true vs textbook definition → pick what the method is FOR.
8. p-value and distance → "far means do not reject" → far = small p = reject.
9. α comparison → ignoring α = 0.01 → reject only if p ≤ α.
10. "Do not reject H0" → "H0 is true" → "not enough evidence against H0".
11. p-value meaning → "probability H0 is true" → "probability of this result if H0 is true".
12. H0 → new sample value → H0 holds the old/claimed value with "=".
13. Paired or independent → same people twice = paired; different people = independent.
14. Three groups → single t-test → ANOVA.
15. Counts → t-test → chi-squared (Fisher if any expected < 5).
16. Chi-squared not significant → "proved independent" → "no evidence of association".
17. R² 0.6062 → "54%" → 60.6%.
18. Regression sign → size only → sign = direction.
19. Model choice → logistic because of a categorical explanatory variable → only a binary dependent variable needs logistic.
20. OR < 1 → "odds rise" → odds fall.
21. Skew → mixed up → right-skew: mean > median; left-skew: mean < median.
22. Add a constant → "SD changes" → SD unchanged.
23. SD vs variance units → SD in original units, variance in squared units.
24. Quartiles → rank vs value → rank = 1 + (k/100)(n − 1), then read the value.
25. SD arithmetic → neighbouring differences → distances from the mean.
26. Histogram for a category → bar chart.
27. Pie/bar chart for a number → histogram/boxplot.
28. Scatter plot with a category → two numerical variables only.
29. Claim inside CI → "proven" → "cannot rule out".
30. Claim just outside CI → "close, so supported" → outside = evidence against.
31. Huge n, tiny effect, tiny p → "an error" → significant but possibly unimportant.
32. Mean imputation → "keeps everything" → keeps the mean, shrinks spread, may create impossible values.
33. Arithmetic order → 3 + 2 × 5 = 13.
34. Predicted value vs change → a + bx vs slope × change in x.
35. t narrower → never; t is wider.
36. Voluntary poll → "too small" → biased by self-selection.
37. A CI statement about the sample → the CI is about the population.
Before submitting any MCQ: name the variable types, name the goal, pick the tool from the tables, then check each wrong option and say why it is wrong.

---------------------------------------------------------------------

# CHAPTER 18. KEYWORD BANK for written answers
Use the exact technical terms. A marker looks for them.
- **Describing data:** observations, variables, categorical, numerical, continuous, discrete, missing values, outlier, skewed, symmetric, median, IQR, mean, standard deviation, range.
- **Data quality:** invalid, implausible, missing, duplicated, inconsistent, imputation, metadata, units, data owner.
- **Estimation:** sample, population, parameter, statistic, estimate, standard error, confidence level, 95% confidence interval, margin of error, critical value, bootstrap.
- **Testing:** null hypothesis, alternative hypothesis, test statistic, p-value, significance level, reject, fail to reject, statistically significant, effect size, evidence against.
- **Assumptions:** random sample, independent observations, approximately Normal, equal variances, constant variance, linear relationship, large sample.
- **Regression:** dependent variable, explanatory variables, coefficient, intercept, slope, residuals, fitted values, R-squared, adjusted R-squared, holding other variables constant, reference level, interaction, multicollinearity, parsimony, AIC.
- **Diagnostics:** residuals vs fitted, Q-Q plot, constant variance (homoscedasticity), heteroskedasticity, leverage, influential point.
- **Logistic:** binary response, log-odds, odds ratio, link function, binomial.
- **Counts:** contingency table, expected count, independence, association, chi-squared, Fisher's exact.
- **Modern Data:** reproducible, replicable, FAIR, metadata, version control, 4 Vs.
- **NLP:** corpus, token, tokenisation, n-gram, stop words, stemming, lemmatisation, vectorisation, TF-IDF, supervised classification, train/test split.

---------------------------------------------------------------------

# Coverage and gaps (honest list)
- Chapters 1 to 8 were checked against your lecture 1 to 4 slide text and quiz material. The slides for lectures 5, 7, 8 and 9 (regression, linear models, model building, logistic regression) were summarised from the earlier notes and the Lecture 9 notes, and I have not yet re-read their slide text line by line. I will check each one when we teach it.
- Not in your repo: Modern Data weeks 5, 7, 9 and 10, the week 10 revision lectures, and the Brightspace practice questions. Sentiment, PCA, imputation and presenting-data content is general knowledge only.
- Not yet in the guide: worked answers to set 2 Q7 to Q10 in this format, and Section B model answers (we should keep the Jan 2025 paper for the end).
- The marking scheme's exact keywords are unknown. Chapter 18 uses standard statistics terms.
