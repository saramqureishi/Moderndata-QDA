# Topics taught so far (first-time-learner explanations)

## Topic 1: data and describing one column
- Data frame: rows = observations, columns = variables (attributes). `dim(DF)` gives rows and columns.
- Variable types: **categorical** (labels; binary = 2 labels; **nominal** = no order, **ordinal** = ordered, e.g. satisfaction scale) and **numerical** (**discrete** = counts; **continuous** = any value in a range).
- Test: does adding two values and dividing by 2 mean anything? If not, it is categorical.
- Trap: categories stored as numbers (group 1/2, region 1/2/3) and ID columns. A mean of them is meaningless. Check the metadata.
- Categorical summaries: frequency, relative frequency, cumulative frequency. Plot: bar chart (in order for ordinal).
- Numerical: **location** (mean, median, mode) and **spread** (range, IQR, SD).
  - Worked data 4, 7, 2, 5, 6, 2: mean 4.333, median 4.5, mode 2, range 5, Q1 2.5, Q3 5.75, IQR 3.25, SD 2.066.
  - Mean is pulled by extreme values; median is not.
- **Percentile positions vs values** (a common slip): position = 1 + (k/100)(n-1) is a rank; look up the value at that rank and interpolate.
- **SD steps:** distances from the mean, square them (they cancel otherwise), add, divide by n-1, square-root (returns to original units). Check: 20, 40, 60 gives SD 20; 10, 20, 30 gives SD 10; adding a constant to all values shifts the mean but leaves the SD unchanged.
- **Skew** is named after the tail side; the mean is pulled toward the tail. Right-skewed (a few very high values): mean > median. Left-skewed (a few very low values): mean < median. "Very long/high" means tail on the right; "very low/short" means tail on the left.
- Boxplot: median line, box = Q1 to Q3, whiskers, dots = outliers (beyond 1.5 x IQR from the box). Good for comparing groups.
- z-score = (value - mean)/SD, the number of SDs from the mean.
- Plot picker: one nominal/ordinal/binary -> bar chart; one continuous -> histogram (or boxplot); numerical by group -> side-by-side boxplots; two numerical -> scatter plot.
- Imputation: filling a gap with the mean keeps the mean but shrinks the spread (distance-from-the-mean example) and can create impossible values (1.5 children). Practice paper Q14: A and B.

## Topic 2: samples and confidence intervals
- Population vs sample; parameter vs estimate. Inferential vs descriptive.
- Samples vary (gumball machine). A CI is a range of plausible values for the parameter. 95% CI: repeated studies would give intervals containing the true value about 95% of the time. (The slides also use the informal "we are 95% confident".)
- Structure: estimate +/- multiplier x standard error (s / sqrt(n)). Bigger n -> narrower. Higher confidence -> wider. Use t for small samples (n < 30).
- Proportion CI: p +/- 1.96 sqrt(p(1-p)/n). 45/100 gives (0.35, 0.55).
- Mean CI: xbar +/- t s/sqrt(n). Rivets: (3.92, 4.36).
- Bootstrap for non-Normal data: resample with replacement, repeat ~1000 times, take the 2.5th and 97.5th percentiles.
- Rule: a claimed value inside the CI is consistent with the data; outside is not.

## Topic 3: hypothesis tests (explanation given; the student has NOT yet answered its check questions)
- H0 (nothing special) vs H1. Test statistic = how many standard errors the estimate is from the H0 value (height example: z = (148-143)/(4.9/sqrt(30)) = 5.6).
- p-value = probability of a result at least this extreme if H0 were true (not the probability H0 is true). If p <= 0.05 reject H0; otherwise don't reject (that does not prove H0).
- CI and test agree: H0's value outside the 95% CI means p < 0.05. For two means H0 is "difference = 0"; for one mean against a claim it is the claimed value.
- Tests: one mean `t.test(x, mu=)`, proportion `prop.test`, normality `shapiro.test` (p < 0.05 means NOT Normal), variances `var.test`, two means `t.test(x, y)` (Welch automatically; non-integer df is the clue), Wilcoxon rank-sum if not Normal (optional).
- Effect size (Cohen's d, r, odds ratio): significant is not the same as important. Garden example: t = -3.873, df = 18, p = 0.0011, CI (-3.08, -0.92), d = -1.73 (large).
- Errors (Type I/II) are marked not assessed.

### Pending check questions for Topic 3
1. If the p-value had been 0.30 instead of 0.0001 in the height example, what do you conclude and what must you NOT conclude?
2. Welch t-test, p = 0.0011, CI for the difference (-3.08, -0.92): decide significance using p, then using the CI, and say they agree.
3. A study reports p = 0.001. What does that tell you, and what does it not tell you about the size of the effect?
