# Detailed notes: Topics 1, 2 and 3 (describing data, confidence intervals, hypothesis tests)

Tags: **[SLIDES]** = from the course slides. **[GENERAL]** = standard knowledge I added; check it against Brightspace.
Numbers in this file were checked by hand.

---------------------------------------------------------------------

## 0. Symbols (read this first)

| Symbol | Name | Meaning |
|---|---|---|
| n | sample size | how many observations in the sample |
| x̄ ("x-bar") | sample mean | average of the sample (a **statistic**) |
| μ ("mu") | population mean | true average of the whole population (a **parameter**, unknown) |
| s | sample standard deviation | spread of the sample values; used when σ is unknown |
| σ ("sigma") | population standard deviation | true spread in the whole population (almost never known) |
| p̂ ("p-hat") | sample proportion | e.g. 54% of 400 voters (a statistic) |
| p or π | population proportion | true proportion in the whole population (a parameter) |
| SE | standard error | how much a statistic (like x̄) varies from sample to sample |
| α ("alpha") | significance level | usually 0.05; 1 - α is the confidence level (0.95 = 95%) |
| df | degrees of freedom | for one mean, df = n - 1 |
| z\* , t\* | critical value ("multiplier") | the number that scales the SE to make an interval |
| H0, H1 | null and alternative hypotheses | "nothing special" vs "something is going on" |

---------------------------------------------------------------------

# PART 1: Describing data (Topic 1) [SLIDES: lec1, pre-reads, CS5702 W2]

## 1.1 Data frame
Rows = observations. Columns = variables (attributes). `dim(DF)` = rows and columns. `str(DF)` shows each column's type. `summary(DF)` shows min, quartiles, median, mean, max, NAs (numerical) or counts (categorical).

## 1.2 Variable types
- **Categorical:** labels. **Binary** = two labels. **Nominal** = no order (course, region). **Ordinal** = ordered labels (satisfaction scale), where the gaps between steps are not necessarily equal.
- **Numerical:** **discrete** (counts, whole steps) or **continuous** (any value in a range).
- Test: does the average of two values mean anything? If no, it's categorical.
- Traps: categories stored as numbers (group = 1/2, region = 1/2/3), ID columns (labels, not quantities), ZIP/postal codes. A mean of these is meaningless. Always check the metadata.
- **Ambiguity:** Lecture 1 lists ordinal under numerical; the Week 2 Modern Data table treats it as its own scale. Say which you assume.

## 1.3 Summaries for one variable
**Categorical:** frequency, relative frequency (proportion), cumulative frequency.
**Numerical:**
- Location: mean (sum/n; pulled by extremes), median (middle of sorted data; not pulled), mode (most frequent).
- Spread: range (max - min), IQR (Q3 - Q1, spread of the middle 50%), SD.
- Worked data: 4, 7, 2, 5, 6, 2 gives mean 4.333, median 4.5, mode 2, range 5, Q1 2.5, Q3 5.75, IQR 3.25, SD 2.066.

**Percentile (R's method)**: position = 1 + (k/100)(n - 1). The position is a **rank**, not a value. Look up the values at the neighbouring ranks and interpolate. (n = 6, 75th: position 4.75, between rank 4 (value 5) and rank 5 (value 6), so 5.75.) For 1, 3, 5, 7, 9: Q1 position 2 gives 3; Q3 position 4 gives 7; IQR = 4. Other textbooks use slightly different quartile methods.

**SD steps:** (1) deviations from the mean, (2) square them (otherwise they sum to 0), (3) add up, (4) divide by n - 1 (sample), (5) square-root (back to original units). Step (4) gives the **variance**. 20, 40, 60: deviations -20, 0, 20; squares 400, 0, 400; sum 800; /2 = 400; sqrt = 20. 10, 20, 30 gives 10.
- SD is always >= 0. It has the same units as the data; variance has squared units. SD says nothing about skew direction.

**Effects of changing data [GENERAL for the multiplication rule]:** add a constant c to every value: mean + c, SD unchanged. Multiply every value by k: mean x k, SD x |k|.

**z-score** = (value - mean)/SD = number of SDs from the mean. Example: mean 70, SD 8, score 86 gives z = 2. Used as an outlier method.

## 1.4 Skew
Skew is named after the **tail side**; the mean is pulled toward the tail.
- Right-skewed (a few very high values: salaries, waiting times): mean > median.
- Left-skewed (a few very low values: an easy exam): mean < median.
- Skewed or extreme values: summarise with median and IQR. Roughly symmetric: mean and SD are fine.

## 1.5 Plots
| Variable(s) | Plot |
|---|---|
| one nominal/binary | bar chart (or pie) |
| one ordinal | bar chart in order |
| one continuous | histogram (shape), boxplot (summary) |
| numerical by group | side-by-side boxplots |
| two numerical | scatter plot |

Boxplot: line = median, box = Q1 to Q3, whiskers, dots = outliers (beyond 1.5 x IQR from the box). Upper fence = Q3 + 1.5 IQR. Example Q1 = 68, Q3 = 84: IQR = 16, upper fence = 84 + 24 = 108.
A histogram has touching bars (continuous); a bar chart has gaps (categories).

## 1.6 Missing values and mean imputation
Filling gaps with the mean leaves the mean unchanged, shrinks the spread, and can create impossible values (1.5 children). That is practice paper Q14 (A and B).

---------------------------------------------------------------------

# PART 2: Confidence intervals (Topic 2) [SLIDES: lect-2]

## 2.1 The three words
- **Population** = whole group. **Sample** = those you measured.
- **Parameter** = true value for the population (fixed, unknown): μ, p.
- **Statistic / estimate** = value computed from the sample: x̄, p̂. It varies from sample to sample.
- **Confidence level** = how reliable the interval-building method is (90%, 95%, 99%). **Chosen by you before looking at the data. Not calculated from data.**

Example: 54% of 400 randomly chosen voters (of 2 million) support a tax. 54% = statistic (p̂). The real % among all 2 million = parameter. 95% = confidence level.

## 2.2 Why samples vary (gumball machine) [SLIDES]
Each coin gives 10 sweets. Counts of red in 5 samples: 3, 4, 7, 5, 6 (proportions 0.3 to 0.7, mean 0.5). With 1000 samples: most common count is 5, and 97.5% fall between 2 and 8. So one sample's estimate is never exactly the truth, and we must quantify the uncertainty.

## 2.3 What a confidence interval is
A range of plausible values for the **parameter**, built from the sample. **Formal meaning:** if you repeated the study many times and built an interval each time, about 95% of those intervals would contain the true value.
- Correct: "about 95% of intervals built this way would contain the true mean." / "We are 95% confident that the true mean lies in this interval" (the slides' informal wording).
- **Wrong readings (quiz Q6):**
  - "95% probability the sample mean is in the interval." The sample mean is always at the exact centre of its own interval, so it is 100% inside.
  - "95% of the sample's values lie in the interval." The CI is about the mean, not about individual values.
  - "95% of all workers have values in the interval." Same error.
- The slides give the formal definition P(A <= θ <= B) = 1 - α, and also an informal one. Strict statisticians avoid "95% probability the true value is in this particular interval" because the true value is fixed and the interval is what varies.

## 2.4 Anatomy of an interval
**CI = estimate ± multiplier × standard error**
- Centre = the estimate (x̄ or p̂).
- **Margin of error (MoE)** = multiplier × SE.
- **Width** = 2 × MoE.
- Multiplier = z\* or t\* (depends on confidence level, and for t on df).

## 2.5 Standard error
- **SD** measures how spread out *individual values* are. **SE** measures how much a *statistic* (like x̄) varies from sample to sample.
- **SE of a mean = s / √n** (σ/√n if σ is known).
- **SE of a proportion = √( p̂(1 - p̂) / n )**.
- **The √n rule:** n in the denominator under a square root.
  - n x 4 gives SE ÷ 2 (and MoE and width ÷ 2). Quiz Q3: n from 100 to 400, SE is **cut in half**.
  - To halve the margin of error you need **4 times** the sample (quiz Q10).
  - [GENERAL] To cut it to a third you need 9 times the sample. Gains get more expensive.
  - Doubling n does NOT halve the SE; it divides it by √2 ≈ 1.41.
- Spread of individuals (s) does not shrink as n grows; SE does.

## 2.6 What makes an interval wider or narrower (all the factors)

Baseline for every row: x̄ = 240, s = 16, n = 64, 95% with z\* = 1.96. SE = 16/√64 = 2. MoE = 1.96 × 2 = 3.92. **CI = (236.08, 243.92). Width = 7.84.** (Quiz Q5.)

| Change (one thing at a time) | SE | Multiplier | MoE | CI | Effect |
|---|---|---|---|---|---|
| baseline: n = 64, s = 16, 95% | 2 | 1.96 | 3.92 | (236.08, 243.92) | |
| **Confidence 90%** [z\* = 1.645, GENERAL] | 2 | 1.645 | 3.29 | (236.71, 243.29) | **narrower** |
| **Confidence 99%** [z\* = 2.576, GENERAL] | 2 | 2.576 | 5.15 | (234.85, 245.15) | **wider** |
| **Larger n = 256** | 1 | 1.96 | 1.96 | (238.04, 241.96) | **narrower** (halved) |
| **Smaller n = 16** | 4 | 1.96 (or t) | 7.84 | (232.16, 247.84) | **wider** (doubled) |
| **More variable data: s = 32** | 4 | 1.96 | 7.84 | (232.16, 247.84) | **wider** (doubled) |
| **Less variable data: s = 8** | 1 | 1.96 | 1.96 | (238.04, 241.96) | **narrower** (halved) |
| **Use t instead of z (small n)** | same | bigger | bigger | wider | **wider** |

Summary rules:
1. **Higher confidence level gives wider** (a bigger multiplier). "More sure" costs precision.
2. **Bigger sample gives narrower** (SE shrinks by √n).
3. **More variable data (larger s) gives wider.**
4. **t instead of z gives wider** (bigger multiplier), especially for small n.
5. The **centre** of the interval (x̄) does not move when you change confidence level; only the width changes (quiz Q7 option D is wrong).
6. [GENERAL] For a proportion, p̂(1 - p̂) is largest at p̂ = 0.5, so proportions near 50% give the widest intervals for a given n.

**Combinations (the extremes):**
- **Widest:** high confidence (99%) + small n + high variability + using t.
- **Narrowest:** low confidence (90%) + large n + low variability.
- To get a **narrow and highly confident** interval you need **lots of data** or **low-variability data**. You cannot get both from a small noisy sample.
- Trade-off: confidence vs precision. You buy precision with more data.
- A wide interval says "we don't know the parameter precisely", not that the data is wrong.

## 2.7 z or t? and σ or s?

**σ vs s:** σ is the population SD (unknown in almost every real problem). s is the SD of your sample, used as an estimate of σ. When you replace σ with s, you add extra uncertainty.

| Situation | Use | Why |
|---|---|---|
| σ known (rare; textbook problems) | **z** (1.96 for 95%) | no extra uncertainty |
| σ unknown, use s, **small n** (the slides: n < 30) | **t** with df = n - 1 | s is itself uncertain, so the interval must be wider |
| σ unknown, **large n** | t ≈ z; either is fine. [GENERAL: R's `t.test` always uses t.] | t and z become almost identical as n grows (slides: similar already at df = 5) |
| **Proportion** | **z** (normal approximation) | valid for large samples; slides' heuristic np > 5 |
| Mean, small n, **data clearly not Normal** | **bootstrap** (or a non-parametric method) | t assumes roughly Normal data (or a large sample) |

- **Why t is wider:** the t distribution has **heavier tails** than the normal, to account for the extra uncertainty from estimating σ with s. So t\* > z\* for the same confidence level, and the interval is wider. (Quiz Q8: D is correct; "t gives narrower intervals" is wrong.)
- As n grows, t\* shrinks toward z\* = 1.96.
- Examples of t\* for 95% [GENERAL unless noted]: df = 5: 2.57; df = 10: 2.23; **df = 11: 2.20 (slides)**; **df = 29: 2.05 (slides)**; df = 30: 2.04; df -> infinity: 1.96. You don't need to memorise these. Know that t\* > 1.96 and falls toward 1.96.
- **Ambiguity:** the slides say "t when n < 30". Many textbooks say "use t whenever σ is unknown", which is always the case in practice. Both agree for small n. For large n the answers are nearly identical. Say which you use.
- In R: `qnorm(0.975)` = 1.96; `qt(0.975, df)` for t. `t.test(x)` gives the CI for a mean. `prop.test(x, n)` for a proportion.

**How the slides' examples differ:**
- n = 30, x̄ = 30.969, s = 18.36: with z the CI is (24.4, 37.5); with t the CI is (24.1, 37.8), a bit wider.
- Rivets: n = 12, x̄ = 4.1375, s = 0.344, t\* = 2.20, SE = 0.344/√12 = 0.0993, MoE = 0.218, CI = (3.92, 4.36).

## 2.8 CI for a proportion [SLIDES]
p̂ ± 1.96 × √(p̂(1 - p̂)/n). Valid for large n (np > 5).
- 45 of 100: p̂ = 0.45, SE = √(0.45 × 0.55/100) = 0.0498, MoE = 0.0975, CI = (0.35, 0.55). R: `prop.test(45, 100)`.
- Voters: p̂ = 0.54, n = 400: SE = 0.0249, MoE = 0.0488, CI = (49.1%, 58.9%). It contains 50%, so you can't rule out an even split.

## 2.9 Bootstrapping [SLIDES]
For when data is not Normal. (1) Resample with replacement from your own data, same size as the original. (2) Compute the statistic (e.g. the mean). (3) Repeat about 1000 times. (4) The 2.5th and 97.5th percentiles of those statistics form a 95% CI. No distribution assumed (non-parametric).

## 2.10 CI and hypothesis testing
- Claimed value **inside** the 95% CI: consistent with the data, can't reject (p > 0.05).
- Claimed value **outside**: evidence against the claim (p < 0.05). Quiz Q9: claim 50 hours, CI (44.2, 48.6): 50 is outside, so evidence against the claim.
- For a **difference** of two means, the "nothing special" value is **0**.
- "Inside" never means "proven true". Say "cannot rule out".

## 2.11 Other ideas that appeared in the quiz
- **Central Limit Theorem** [SLIDES: week 2 extension, NOT assessed]: for large n, the sampling distribution of x̄ is approximately Normal around μ with SD σ/√n, even when the population is skewed. Individual samples do not become Normal. The SE is not the population SD.
- **Voluntary response bias** [GENERAL]: a poll where people choose to respond is unrepresentative; a large sample doesn't fix how people were chosen.

## 2.12 Common mistakes
1. Calling a sample percentage a "confidence level". It's a statistic.
2. Thinking larger n does nothing, or that halving n is the way to a narrower interval.
3. Doubling n to halve the error (need 4x).
4. Saying "95% probability the true value is in the interval" as a strict statement, or that the sample mean might be outside its own interval.
5. Higher confidence = narrower. (It's wider.)
6. t gives narrower intervals. (Wider.)
7. Reading "inside the CI" as "proved".

## 2.13 Quiz bank with reasons (Topic 2)
1. 54% from 400 of 2 million voters: **B, a sample statistic (p̂)**. Not a confidence level.
2. Open homepage poll, 12,000 replies: **B, voluntary response bias**. Not sample size.
3. n from 100 to 400, SE: **C, cut in half** (SE = σ/√n).
4. CLT, large samples from right-skewed population: **D, approximately normal, centred at μ**.
5. n = 64, x̄ = 240, s = 16, z\* = 1.96: **B, (236.08, 243.92)**.
6. 95% CI (28.4, 33.6) minutes: **A, about 95% of intervals built this way would contain the true mean**.
7. 90% to 99% with the same data: **C, wider (larger critical value)**.
8. Why t for n = 15 with unknown σ: **D, heavier tails to account for the extra uncertainty of estimating σ with s**. (Not "narrower".)
9. Claim 50, CI (44.2, 48.6): **D, evidence against the claim because 50 lies outside the interval**.
10. Halve the margin of error: **C, multiply the sample size by 4**.

---------------------------------------------------------------------

# PART 3: Hypothesis tests (Topic 3) [SLIDES: lec3]

## 3.1 The question
Is a result real, or luck? Example: official average height of 12-year-olds is 143 cm. A sample of 30 averages 148 cm (s = 4.9).

## 3.2 Four steps
1. **State H0 and H1.** H0: μ = 143 (nothing special). H1: μ ≠ 143.
2. **Test statistic** = (x̄ - μ0)/(s/√n) = (148 - 143)/(4.9/√30) ≈ 5.6: the number of standard errors from the H0 value.
3. **p-value** = probability of a result at least this extreme **if H0 were true**. Here about 0.0001. It is not "the probability H0 is true".
4. **Decide.** p <= α (0.05): reject H0. p > α: do not reject H0 (not enough evidence; this does not prove H0). "If the p-value is low, the null must go."

## 3.3 Tests and when to use them [SLIDES]
| Question | R |
|---|---|
| one mean vs a value | `t.test(x, mu = v)` (one-sample t-test) |
| one proportion | `prop.test(x, n, p = p0)` |
| is data Normal? | Q-Q plot (straight line = Normal); `shapiro.test` (H0 = Normal; p < 0.05 means NOT Normal); K-S test |
| equal variances (two samples) | `var.test(x, y)` (F test) |
| two means, independent | `t.test(x, y)` or `t.test(y ~ g)`; Welch automatic if variances differ (non-integer df, e.g. 174.45); Student if `var.equal = TRUE` |
| two means, not Normal | Wilcoxon rank-sum (optional) |

- For a one-sample test against 9.5 (practice Q1): the claimed value is 9.5, not 0. Option E in the paper is a trap.
- Gardens: Welch t = -3.873, df = 18, p = 0.0011, CI for the difference (-3.08, -0.92), means 3 vs 5. CI excludes 0 and p < 0.05, so the means differ.
- `lm(y ~ group)`, `aov(y ~ group)` and `t.test(var.equal = TRUE)` give the same answer for two groups (t² = F).

## 3.4 Effect size
Significant does not mean important. With large n, tiny effects get tiny p-values. Report an effect size: Cohen's d (two means; gardens d = -1.73, "large" per the slides; [GENERAL] rough guide 0.2 small, 0.5 medium, 0.8 large), Pearson r, odds ratio.

## 3.5 Errors [SLIDES: marked **not assessed**]
Type I = reject H0 when it's true (probability α). Type II = fail to reject H0 when it's false. Power = 1 - β.

## 3.6 Common mistakes
1. "p = 0.40, so H0 is proven true." (No: not enough evidence against it.)
2. "p = 0.03 means a 3% chance H0 is true." (No.)
3. Checking whether the CI contains 0 for a one-sample test against a non-zero value.
4. Ignoring effect size.
5. Using Student's t-test when variances differ (R uses Welch automatically).

## 3.7 Pending check questions (not yet answered)
1. In the height example, suppose p = 0.30 instead of 0.0001. What do you conclude, and what must you NOT conclude?
2. Welch test: p = 0.0011, CI for the difference (-3.08, -0.92). Decide significance using p, then using the CI, and say they agree.
3. A study reports p = 0.001. What does it tell you, and what does it not tell you about the size of the effect?

---------------------------------------------------------------------

# PART 4: Quiz bank (Topic 1) with reasons
1. Each column in a tidy dataset: **a single variable/attribute**.
2. Satisfaction from "Very Dissatisfied" to "Very Satisfied": **ordinal categorical** (ordered categories).
3. Right-skewed income: **median and IQR** (resistant to extremes).
4. Strongly left-skewed: **mean < median** (the long left tail pulls the mean down).
5. Q1 = 68, Q3 = 84: IQR = 16, upper fence = 84 + 1.5 x 16 = **108**.
6. One continuous numerical column: **histogram**.
7. Add 10 to every value: **mean + 10, SD unchanged**.
8. SD preferred over variance: **SD is in the same units as the data**. (SD is never negative and says nothing about skew.)
9. Postal codes stored as integers: **nominal categorical** (labels; averaging is meaningless).
10. Mean 70, SD 8, score 86: **z = (86 - 70)/8 = 2.0**, two SDs above the mean.
