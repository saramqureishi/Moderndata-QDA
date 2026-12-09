# CS5802 Study Guide (read in order, first-time learner)

Covers CS5701 QDA and CS5702 Modern Data for the joint CS5802 exam.

How this guide is built
- Chapters follow the order you learn things. Each chapter uses the same layout: **The idea in plain words, Key terms, How it works, Scenarios, How to write it in the exam, Traps.** Later chapters use ideas from earlier ones, and I say so.
- Tags: **[SLIDES]** = from your lecture slides. **[GENERAL]** = standard knowledge, not in your repo. **[QUIZ]** = pattern from the lecturer's practice questions.
- The "How to write it in the exam" boxes show exam-style sentences using the correct statistical terms. There are no official model answers (the lecturer does not release them), so these follow the lecturer's stated criteria: explain reasons, state assumptions, be specific. See Chapter 19.
- Read Chapters 1 to 12 for QDA, 13 to 18 for Modern Data, 19 for the exam and Section B, 20 for practice questions, 21 for the trap bank.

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

## How to write it in the exam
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

## How to write it in the exam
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

## How to write it in the exam
"Hours is a continuous numerical variable and course is categorical, so side-by-side boxplots show the distribution of hours for each course."

## Good-graph rules [SLIDES W6, full list in Chapter 14.4]
Label variables, units and sources; use fair scales; only connect points when the connection means something (never join unordered categories with a line); show uncertainty; avoid dual y-axes.

---------------------------------------------------------------------


# CHAPTER 4. Samples, populations and estimates

## 4.1 Why this chapter matters
Chapters 1 to 3 were about **describing** the data in front of you. From now on the question changes: *what do these data tell us about the bigger group they came from?* Using a sample to say something about a bigger group is called **inference**. Your lecture calls this the move "from descriptive to inferential statistics" [SLIDES lect-2]. Chapters 4 to 12 are all inference.

## 4.2 Population and sample
- **Population:** every person or thing you want to know about. Example: all 2 million registered voters in a region.
- **Sample:** the ones you actually measured. Example: the 400 voters you phoned.
- **Why not measure everyone?** It is usually too expensive or too slow, and sometimes impossible. A battery maker cannot test every battery until it dies, or there would be none left to sell.

**Analogy.** You cook a big pot of soup. To check the salt you taste one spoonful. The pot is the population. The spoonful is the sample. You judge the whole pot from the spoonful.

## 4.3 Parameter and statistic
These two words are the core of the chapter.
- A **parameter** is a number that describes the **population**. There is one true value, but you do not know it, because you never measure everyone. Symbols: **μ** ("mu") for a population mean, **p** (or π) for a population proportion.
- A **statistic** (also called an **estimate**) is a number you **calculate from the sample**. You know it exactly, but it would be different if you had picked a different sample. Symbols: **x̄** ("x-bar") for a sample mean, **p̂** ("p-hat") for a sample proportion.
- We use the statistic as our best guess for the parameter.

**Memory aid:** **P**opulation goes with **P**arameter. **S**ample goes with **S**tatistic.

**Clue words in a question:**
- "true", "real", "all", "everyone in the population" → parameter.
- "in the sample", "the survey found", "of the 400 asked" → statistic.

| Statement | Which is it? | Why |
|---|---|---|
| 54% of the 400 surveyed voters support the tax | statistic (p̂) | calculated from the 400 in the sample |
| The real % of all 2 million voters who support it | parameter (p) | describes the whole population, unknown |
| Mean sleep of 6.8 hours from a survey of 50 students | statistic (x̄) | calculated from the 50 |
| "The true average sleep of all students at the university" | parameter (μ) | "true" and "all" |
| The "95%" in a 95% confidence interval | confidence level | chosen by you (Chapter 6); not calculated from data |

## 4.4 Why samples vary: the gumball machine [SLIDES lect-2, explained step by step]
The lecture uses one example to show that a sample never gives exactly the true value.
1. **The set-up.** A gumball machine holds thousands of red and blue sweets. You cannot see inside. Each coin gives you 10 sweets. The question: what proportion of the sweets in the machine are red? That proportion is the **parameter**.
2. **One coin.** You get 6 red out of 10, so the sample proportion is 6 ÷ 10 = 0.6. Is the machine 60% red? You cannot tell from one handful.
3. **Five coins.** The five handfuls give 3, 4, 7, 5 and 6 red. That is proportions 0.3, 0.4, 0.7, 0.5 and 0.6. The machine did not change, yet every handful gave a different answer. The average of the five is 0.5.
4. **A thousand coins.** The lecture draws a histogram of the number of red sweets in 1,000 handfuls:
   - The most common result is 5 red out of 10.
   - The average proportion across the 1,000 handfuls is about 0.500.
   - Only about 25 handfuls gave as few as 1 red, or as many as 9.
   - In 97.5% of handfuls the count was between 2 and 8.
   - About 65% of handfuls gave a proportion between 0.4 and 0.6.
5. **The lesson.** One sample's estimate wobbles around the truth. Values near the truth are common, and values far from it are rare. So we should not trust a single number on its own. We need a way to say how far off it might be. Chapter 5 (standard error) measures the wobble. Chapter 6 (confidence intervals) turns it into a range.

The histogram of an estimate across many repeated samples is called a **sampling distribution** [GENERAL term]. You do not need the term, but it helps to know what the gumball histogram is.

## 4.5 Random samples and bias
- A **random sample** means every member of the population had a chance of being picked, and chance (not someone's choice) decided who was picked. A random sample tends to look like the population.
- **Bias** is an error that pushes the estimate in one direction every time. It is different from the random wobble in 4.4, which goes up and down by chance.
- **Voluntary response bias** [GENERAL]: people choose themselves, as in an open poll on a website. The people who bother to answer are usually not typical. Example: a tech blog asks its readers whether they prefer dark mode, and 12,000 reply. The readers are more tech-minded and more opinionated than smartphone users in general, so the result is unrepresentative.
- **A bigger sample reduces the random wobble but does not fix bias.** 12,000 biased replies are still biased. Soup analogy: if you only ever taste from the unstirred top of the pot, tasting more spoonfuls from the top still misleads you.
- **The population size barely matters** [GENERAL]. 400 randomly chosen voters out of 2 million is plenty to estimate a proportion well. What matters is how many you sampled and how you chose them.

## 4.6 Confidence level (a first look)
A confidence level, such as 90%, 95% or 99%, is a number **you choose** before building an interval. It says how reliable the *method* is. It is not calculated from the data. Chapter 6 explains it fully.

## 4.7 How to write it in the exam
- "The 54% is a sample statistic, calculated from the 400 voters surveyed. It is an estimate of the population parameter, the true proportion among all 2 million voters, which is unknown."
- "The poll is unreliable because respondents selected themselves (voluntary response bias), so they are unlikely to represent all smartphone users. A large number of responses does not remove this bias."

## 4.8 Traps
- Calling a sample percentage a "confidence level". It is a statistic.
- Thinking the population "has no true value". It has one; we just do not know it.
- Blaming a bad poll on sample size when the real problem is how people were chosen.

## 4.9 Check yourself
1. A café weighs 25 of today's croissants and finds a mean of 62 g. Is 62 g a parameter or a statistic?
2. "The true mean weight of every croissant the café makes." Parameter or statistic?
3. A radio station asks listeners to phone in their opinion and 5,000 call. What is the main problem?

Answers: 1. Statistic (from the 25 weighed). 2. Parameter ("true", "every"). 3. Voluntary response bias: callers chose themselves, so they are not representative. More callers would not fix it.

---------------------------------------------------------------------

# CHAPTER 5. Standard error: how much does an average wobble?

## 5.1 The question
Chapter 4 showed that each sample gives a slightly different estimate. The **standard error (SE)** puts a number on that wobble: roughly, how far a sample mean typically lands from the true mean.

## 5.2 SD and SE are different things
This is the most common confusion in the topic.
- **Standard deviation (SD, written s for a sample)** describes how spread out the **individual values** are (Chapter 2).
- **Standard error (SE)** describes how much the **sample mean** would move if you took another sample of the same size.

**Analogy.** Adult heights vary a lot from person to person: one person is 155 cm, the next is 190 cm. That spread is the SD, perhaps about 10 cm. But if you take groups of 100 people and work out each group's average height, the averages barely differ from group to group, because tall and short people cancel out inside each group. The spread of those averages is the SE, perhaps about 1 cm.

## 5.3 The formula, step by step
**SE of a mean = s ÷ √n**
- s = the sample standard deviation (in the data's units).
- n = the sample size.
- √n = the square root of n.

Steps: (1) work out √n; (2) divide s by it. Always take the square root **first**.

**Why does a bigger n give a smaller SE?** With more values in the average, the high ones and low ones cancel out more, so the average moves less from sample to sample. The square root means the gain is slow: you need a lot more data for a little more precision.

## 5.4 Worked examples
**Example 1 (s = 10).**

| n | √n | SE = 10 ÷ √n |
|---|---|---|
| 4 | 2 | 5 |
| 16 | 4 | 2.5 |
| 64 | 8 | 1.25 |
| 100 | 10 | 1 |

**Example 2: heights of 12-year-olds** [SLIDES lec3]. s = 4.9 cm, n = 30. √30 ≈ 5.48. SE = 4.9 ÷ 5.48 ≈ **0.89 cm**. Individual heights vary by about 4.9 cm, but the average of 30 children varies by less than 1 cm.

**Common wrong working.** "SE = 148 − 143 = 5" and "5 ÷ 30 = 0.16". The 5 is the *difference* between the sample mean and a claimed value; it is not the SE. And SE divides s by √n, never by n.

## 5.5 The square-root rule (how n changes SE)
Because n sits under a square root:

| Change in n | Change in SE | Why |
|---|---|---|
| × 4 | ÷ 2 (halves) | √4 = 2 |
| × 9 | ÷ 3 | √9 = 3 |
| × 100 | ÷ 10 | √100 = 10 |
| × 2 | ÷ 1.41 (not halved) | √2 ≈ 1.41 |
| ÷ 4 (a quarter as much data) | × 2 (doubles) | √4 = 2 |

Check: s = 12. n = 9 → SE = 12 ÷ 3 = 4. n = 36 (4 times bigger) → SE = 12 ÷ 6 = 2, which is half.

## 5.6 SE of a proportion
For a yes/no question the sample proportion p̂ has

**SE = √( p̂ × (1 − p̂) ÷ n )**

Worked example [SLIDES lect-2 numbers]: 45 of 100 say yes, so p̂ = 0.45.
1. p̂ × (1 − p̂) = 0.45 × 0.55 = 0.2475.
2. Divide by n: 0.2475 ÷ 100 = 0.002475.
3. Square root: √0.002475 ≈ **0.0497**.

The same ×4 rule applies, because n is again under a square root. [GENERAL] For a fixed n, p̂(1 − p̂) is largest when p̂ = 0.5, so proportions near 50% have the largest SE.

## 5.7 What does not shrink
More data does **not** make the individual values less spread out. s stays about the same as n grows. Only the SE (the wobble of the average) shrinks.

## 5.8 Where SE is used next
- Chapter 6: a confidence interval is estimate ± multiplier × **SE**.
- Chapter 7: a test statistic is (estimate − claimed value) ÷ **SE**.
So an SE mistake breaks both.

## 5.9 How to write it in the exam
- "The standard error is s/√n, so quadrupling the sample size halves the standard error, and therefore halves the margin of error."
- "The standard deviation describes the spread of individual values; the standard error describes the precision of the sample mean."

## 5.10 Traps
- Dividing by n instead of √n.
- Treating the SD and the SE as the same thing.
- "Double the sample to halve the error". You need four times the sample.
- Using the difference between a mean and a claim as if it were the SE.

## 5.11 Check yourself
1. s = 20, n = 25. What is the SE?
2. You quadruple n to 100, same s. What is the new SE?
3. A poll wants its SE to be a third as big. How many times bigger must n be?

Answers: 1. 20 ÷ 5 = 4. 2. 20 ÷ 10 = 2 (halved). 3. 9 times (√9 = 3).

---------------------------------------------------------------------

# CHAPTER 6. Confidence intervals

## 6.1 The idea
A single estimate ("the mean is 6.8 hours") hides the wobble from Chapter 4. A **confidence interval (CI)** gives a **range of plausible values for the parameter** instead, for example 6.2 to 7.4 hours.

**Analogy.** Guessing a stranger's age. "Exactly 35" is probably wrong. "Between 30 and 40" is much more likely to be right, but less precise. A CI makes that trade-off explicitly.

Your slides describe a CI as the likely range in which the mean (or proportion) would fall if the sampling were repeated, and stress that the more confident you want to be, the wider the interval [SLIDES lect-2].

## 6.2 The parts of an interval
**CI = estimate ± multiplier × SE**

| Part | Meaning | Example (mean sleep) |
|---|---|---|
| Estimate | the sample mean x̄ (or proportion p̂); the centre | 6.8 |
| SE | the wobble of the estimate (Chapter 5) | 0.3 |
| Multiplier (critical value) | how many SEs to go each side; depends on the confidence level, and on z vs t | 2 (roughly) |
| Margin of error | multiplier × SE | 0.6 |
| Interval | estimate − margin to estimate + margin | (6.2, 7.4) |
| Width | 2 × margin | 1.2 |

**Reading an interval backwards.** Given (6.2, 7.4):
- centre = (6.2 + 7.4) ÷ 2 = 6.8 (this is the sample mean);
- margin = (7.4 − 6.2) ÷ 2 = 0.6.
The sample mean is always exactly in the middle of its own interval.

## 6.3 Where does 1.96 come from?
1. Chapter 4 showed that sample means pile up around the true mean in a bell-shaped histogram. This bell shape is the **Normal distribution**.
2. A known fact about any Normal curve: **95% of it lies within 1.96 SDs of its centre**. For sample means the "SD" of that curve is the SE. So 95% of sample means land within 1.96 SEs of the true mean.
3. Turn it around: if you start from *your* sample mean and go 1.96 SEs each way, you will reach the true mean in 95% of samples. That is why the 95% multiplier is 1.96.
4. Other levels use other multipliers [GENERAL]: 90% → 1.645; 95% → **1.96** [SLIDES]; 99% → 2.576. More confidence means going further each way, so a wider interval.
5. In R, `qnorm(0.975)` gives 1.96 [SLIDES]. Why 0.975? A 95% interval leaves 5% outside, split as 2.5% in each tail. The upper cut-off has 97.5% of the curve below it. Your slides write this as using α/2 = 0.025, where α = 1 − confidence level.

## 6.4 z or t? (when to use which)
### What z and t are
Both are **multipliers** for the formula in 6.2.
- **z** comes from the Normal curve. For 95% it is always 1.96.
- **t** comes from the **t distribution**: a bell curve like the Normal but with fatter tails, so its 95% multiplier is bigger than 1.96. How much bigger depends on the **degrees of freedom (df)**. For a single mean, **df = n − 1**.

| df | t multiplier for 95% |
|---|---|
| 5 | 2.57 [GENERAL] |
| 8 | 2.31 [GENERAL] |
| 11 | 2.20 [SLIDES rivets] |
| 29 | 2.05 [SLIDES] |
| 99 | 1.98 [GENERAL] |
| very large | 1.96, the same as z |

### Why t exists (the key idea)
The SE formula needs the population SD, σ. We almost never know σ, so we use the sample SD, s, in its place. But **s is itself an estimate**: it wobbles from sample to sample like everything else.
- With a **large** sample, s is a reliable estimate of σ, so treating it as exact does little harm. z is fine.
- With a **small** sample, s can easily come out too small just by luck. The interval would then be too narrow and miss the truth more than 5% of the time. The t multiplier is bigger to make up for this extra uncertainty. As n grows, s becomes reliable and t shrinks towards 1.96.

**Analogy (no technical terms).** You want to guess how far a darts player's throws usually land from the bullseye. If you have seen only 3 throws, you are unsure about the player's spread itself, so you leave yourself a bigger safety margin. After 300 throws you know the spread well, and the extra margin is no longer needed. t is the bigger safety margin for small samples.

### Your slides' rule [SLIDES lect-2, explained]
- "Student's t distribution is used instead of the normal distribution when sample sizes are small (n < 30)."
- "Student's t produces bigger intervals."
- "t and z are similar already for df = 5": on the slide's plot the two curves are already close at df = 5.
- Rivets example: "Given the small sample size and the need to estimate the s.d. from the sample too, we should use t." Both reasons together (small n, and SD estimated from the sample) are the reason for t.

### The decision, step by step
1. **Is it a proportion (yes/no data) or a mean (numerical data)?**
   - Proportion → **z**, provided the sample is large enough. The slides' rule of thumb is **np > 5**: n × p̂ (the number of "yes" answers) should be more than 5. Example: n = 100, p̂ = 0.45 gives 45, which is fine. n = 20, p̂ = 0.1 gives 2, which is too small. [GENERAL] Many books also ask for n(1 − p̂) > 5. t is not used for proportions in this course: there is no separate s to estimate, because the proportion's SE is worked out from p̂ itself.
   - Mean → go to step 2.
2. **Do you know the population SD σ?** Almost never. If you did (textbook only), you would use **z**.
3. **Is the sample large (n ≥ 30)?** → **z** (1.96) is fine, because s is reliable. t would give almost the same answer.
4. **Is the sample small (n < 30)?**
   - Data roughly Normal (a histogram looks roughly bell-shaped, no extreme values) → **t with df = n − 1**.
   - Data clearly not Normal (strongly skewed or extreme values) → **bootstrap** (6.10). The z and t methods assume the sample mean follows a bell curve. That is true if the data are roughly Normal, or if the sample is large enough for the averaging to smooth things out (the Central Limit Theorem, not assessed). With small, skewed data neither is true [SLIDES lect-2, slide 38].

| Situation | Use | Reason |
|---|---|---|
| Proportion, np > 5 | z | normal approximation; no separate s to estimate |
| Mean, σ known (rare) | z | nothing extra to estimate |
| Mean, large n (n ≥ 30) | z (t is almost identical) | s is a reliable estimate of σ |
| Mean, small n (n < 30), roughly Normal | t, df = n − 1 | s is uncertain, so a bigger multiplier |
| Mean, small n, clearly not Normal | bootstrap | the bell-curve assumption fails |

[GENERAL] In practice, R's `t.test()` always uses t, whatever the sample size. For large n this makes no real difference. Many textbooks say "use t whenever σ is unknown"; your slides say "t when n < 30". Both give the same choice for small samples.

### Worked comparison: z vs t on the same data
Sample of n = 9, x̄ = 20, s = 6. SE = 6 ÷ √9 = 6 ÷ 3 = 2.
- With z: margin = 1.96 × 2 = 3.92. CI = (16.08, 23.92).
- With t (df = 8, multiplier 2.31): margin = 2.31 × 2 = 4.62. CI = (15.38, 24.62). **Wider.**
- Correct choice: **t**, because n = 9 is small and s is estimated from the sample.

Now n = 100, same x̄ = 20 and s = 6. SE = 6 ÷ 10 = 0.6.
- z: margin 1.96 × 0.6 = 1.18. t (df 99, 1.98): margin 1.19. Almost the same, so either is fine.

## 6.5 Worked CIs for a mean from your slides
**Large sample, z** [SLIDES lect-2]: n = 30, x̄ = 30.969, s = 18.36.
1. SE = 18.36 ÷ √30 = 18.36 ÷ 5.477 ≈ 3.352.
2. z margin = 1.96 × 3.352 ≈ 6.57. CI = (24.4, 37.5).
3. With t (df = 29, multiplier 2.05): margin ≈ 6.87. CI = (24.1, 37.8), a little wider.
Note: the slide text says "t with 30 df" but the R command it shows is `qt(0.975, 29)`. df = n − 1 = 29 is correct; "30 df" looks like a slip in the slide.

**Small sample, t: rivets** [SLIDES lect-2]: 12 rivets, x̄ = 4.1375 tonnes, s = 0.344.
1. Small n and s estimated from the sample → t, df = 12 − 1 = 11, multiplier 2.20.
2. SE = 0.344 ÷ √12 = 0.344 ÷ 3.464 ≈ 0.0993.
3. Margin = 2.20 × 0.0993 ≈ 0.218.
4. CI = 4.138 ± 0.218 = **(3.92, 4.36) tonnes**. In R: `t.test(shear, conf.level = 0.95)`.

**Quiz example, z**: n = 64 coffee cups, x̄ = 240 mL, s = 16. SE = 16 ÷ 8 = 2. Margin = 1.96 × 2 = 3.92. CI = (236.08, 243.92) mL.

## 6.6 CI for a proportion
**Formula** [SLIDES]: p̂ ± z × √( p̂(1 − p̂) ÷ n ). Valid when np > 5.

**Worked** [SLIDES numbers]: 45 of 100. SE ≈ 0.0497 (Chapter 5.6). Margin = 1.96 × 0.0497 ≈ 0.097. CI ≈ (0.35, 0.55). In R: `prop.test(45, 100)` gives about (0.35, 0.55). [GENERAL] `prop.test` uses a slightly different method, so its numbers can differ a little from the hand formula.

**Worked (voters)**: 54% of 400. SE = √(0.54 × 0.46 ÷ 400) ≈ 0.0249. Margin ≈ 0.049. CI ≈ (0.491, 0.589). It includes 0.50, so we cannot rule out an even split.

## 6.7 What makes the interval wider or narrower
Everything comes from one line:

**width = 2 × multiplier × s ÷ √n**

Change one thing at a time and ask which part moved.

| Change (everything else the same) | Which part moves | Effect on the interval |
|---|---|---|
| Confidence 95% → 99% | multiplier goes up (1.96 → 2.576) | **wider** |
| Confidence 95% → 90% | multiplier goes down (1.96 → 1.645) | **narrower** |
| Bigger n | √n goes up, so SE goes down | **narrower** |
| Smaller n | SE goes up (and t may be needed) | **wider** |
| Bigger s (more variable data) | SE goes up | **wider** |
| Smaller s | SE goes down | **narrower** |
| t instead of z | multiplier goes up | **wider** |
| n × 4 | SE halves | **half as wide** |
| Nothing changes | | **same** |
| Higher confidence AND bigger n | multiplier up, SE down | **cannot tell without numbers** |

**Worked grid** (baseline x̄ = 240, s = 16, n = 64, 95%, SE = 2):

| Version | SE | Multiplier | Margin | CI |
|---|---|---|---|---|
| Baseline 95% | 2 | 1.96 | 3.92 | (236.08, 243.92) |
| 90% | 2 | 1.645 | 3.29 | (236.71, 243.29) narrower |
| 99% | 2 | 2.576 | 5.15 | (234.85, 245.15) wider |
| n = 256 | 1 | 1.96 | 1.96 | (238.04, 241.96) narrower, half the width |
| n = 16 | 4 | 1.96 (strictly t) | 7.84 | (232.16, 247.84) wider |
| s = 32 | 4 | 1.96 | 7.84 | (232.16, 247.84) wider |

Points to remember:
- **The centre never moves** when you change the confidence level. Only the width changes.
- **Higher confidence costs precision.** To be more sure of catching the true value, you must cast a wider net.
- **The only way to get an interval that is both narrow and highly confident is more data** (or less variable data).
- Widest possible: 99%, small n, very variable data, t. Narrowest: 90%, large n, little variability.
- More data fixes random wobble, **not bias** (Chapter 4.5).

## 6.8 What "95% confidence" really means
**The correct meaning:** if you repeated the whole study many times, each time taking a new sample and building a 95% interval, about **95% of those intervals would contain the true value**.

**Picture it.** 100 researchers each take their own sample and build their own 95% CI. About 95 intervals capture the true mean and about 5 miss it. Your interval is one of the 100, and you cannot tell whether it is one of the misses. The 95% describes how often the **method** works.

Your slides give the formal definition P(A ≤ θ ≤ B) = 1 − α. Here θ is the true parameter, and A and B are the ends of the interval. In plain words: before you take the sample, the chance that the interval you are about to build will contain θ is 1 − α (95%). The ends A and B change from sample to sample. θ stays fixed. The slides also use the informal phrase "we are 95% confident the true value is in the interval", which is fine as shorthand.

**Wrong readings, and why they are wrong:**

| Wrong statement | Why it is wrong |
|---|---|
| "95% of the people / data values lie in the interval." | A CI is about the **mean** (or proportion), not individuals. Individual values spread much more widely. |
| "There is a 95% chance the **sample** mean is in the interval." | The sample mean is the exact centre of its own interval, so it is always inside. |
| "The true value is exactly the sample value." | The sample value is only an estimate. |
| "A 99% interval would be narrower." | It is wider (6.7). |
| "The CI shows the sample proportion is between a and b." | True but useless: we already know the sample proportion, and a CI is a statement about the **population**. |

## 6.9 Using a CI to check a claim
- If the claimed value is **inside** the 95% CI, the data are **consistent** with the claim: we **cannot rule it out**. This does **not** prove the claim.
- If the claimed value is **outside**, the data give **evidence against** the claim (at the 5% level). Chapter 7 shows this is the same decision as a hypothesis test.
- Example: a maker claims batteries last 50 hours. CI = (44.2, 48.6). 50 is outside, so there is evidence against the claim. Being "close to" the upper end does not matter: it is either in or out.
- For a **difference** between two groups, the "nothing special" value is **0**. A CI for the difference that contains 0 means no evidence of a difference.

## 6.10 When the data are not Normal: bootstrapping [SLIDES lect-2]
**The problem.** The z and t methods assume the sample mean follows a bell curve. That holds if the data are roughly Normal, or if the sample is large. With a small, skewed sample, the interval can be misleading.

**The idea.** Use your own data to see how much the mean wobbles, instead of assuming a bell curve.
1. Draw a new sample **with replacement** from your data, the same size as the original. "With replacement" means a value can be picked more than once.
2. Work out the statistic (e.g. the mean) of this resample.
3. Repeat many times (e.g. 1,000).
4. Line up the 1,000 means from smallest to largest. The **2.5th and 97.5th percentiles** are the ends of a 95% CI.

**Tiny example.** Data: 2, 4, 9. One resample might be 4, 4, 9 (mean 5.67). Another, 2, 9, 9 (mean 6.67). Another, 2, 2, 4 (mean 2.67). Repeat 1,000 times, sort the means, and take the 25th and 975th values.

Bootstrapping is **non-parametric**: it does not assume any particular distribution such as the Normal. The slides call it "an assumption-light alternative" when you are unsure whether the t method's assumptions hold.

## 6.11 R functions you should recognise
- `t.test(x)` → CI for a mean (uses t). `t.test(x, conf.level = 0.99)` → a 99% CI.
- `prop.test(45, 100)` → CI for a proportion.
- `qnorm(0.975)` → 1.96. `qt(0.975, df = 11)` → 2.20.

## 6.12 CI or hypothesis test?
- A **CI** estimates a range of plausible values for a parameter.
- A **hypothesis test** checks a specific claim (Chapter 7).
- They agree: a claimed value outside the 95% CI corresponds to p < 0.05.

## 6.13 How to write it in the exam
- "The 95% confidence interval for the mean is (3.92, 4.36) tonnes. We are 95% confident that the true mean shearing strength lies in this range; that is, about 95% of intervals built this way from repeated samples would contain the true mean."
- "Because the sample is small (n = 12) and the population standard deviation is unknown and estimated by s, the t distribution with 11 degrees of freedom is used. This gives a wider interval than z, which allows for the extra uncertainty in estimating the standard deviation."
- "The interval is narrower than before because the larger sample reduces the standard error."
- "The interval is wider because a 99% confidence level requires a larger critical value."
- "Since 50 hours lies outside the 95% confidence interval, the data provide evidence against the manufacturer's claim."
- "Since 0.5 lies inside the interval, we cannot rule out an even split."

## 6.14 Traps
- Saying higher confidence gives a narrower interval. It is wider.
- Saying t gives a narrower interval. It is always wider than z.
- Using df = n instead of n − 1.
- Using t for a proportion. Proportions use z (check np > 5).
- Saying "the claim is proven" because it lies inside the CI.
- Reading the 95% as being about individuals or the sample.
- Changing the confidence level and moving the centre. The centre stays put.

## 6.15 Check yourself
1. n = 15, x̄ = 50, s known only from the sample, data roughly bell-shaped. z or t? What df?
2. 120 out of 400 customers said "yes". You want a CI for the proportion. z or t? Is the np > 5 rule met?
3. n = 8 waiting times, one of them enormous (very skewed). Which method?
4. A 95% CI is (10, 14). What are the sample mean and the margin of error?
5. You move from 95% to 90% confidence on the same data. What happens to the width and the centre?

Answers: 1. t, df = 14 (small n, s estimated). 2. z; n × p̂ = 400 × 0.3 = 120 > 5, so yes. 3. Bootstrap (small and clearly not Normal). 4. Mean 12, margin 2. 5. Narrower; the centre stays the same.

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

## How to write it in the exam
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

## How to write it in the exam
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

## How to write it in the exam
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

## How to write it in the exam
"We use a linear model because the response is numerical. The categorical variable is entered as dummy variables relative to the reference level. Adjusting for GPA, course ... "

## Traps
- A single t-test for three groups.
- Forgetting which level is the reference.
- Concluding "no effect" from a non-significant result (absence of evidence is not evidence of absence).

---------------------------------------------------------------------


# CHAPTER 11. Multiple regression and model building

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

## Data quality
See Chapter 15 (data quality, missingness, cleaning and imputation), which collects all of it in one place.

## How to write it in the exam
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

## How to write it in the exam
- "The response is binary, so we use logistic regression."
- "The odds ratio of 0.79 means that each extra unit of weight multiplies the odds of infection by 0.79, a 21% decrease."
- "Linear regression is unsuitable because it can predict probabilities outside 0 and 1."

## Traps
- "The probability goes up by 0.42" (the OR multiplies the **odds**).
- A negative coefficient is a decrease. OR < 1 is a decrease.
- Interpreting the intercept's OR. Mixing up z (glm) and t (lm).

---------------------------------------------------------------------


# CHAPTER 13. R basics (what the exam expects you to read and recognise)

## The idea in plain words
You will not write code in the exam [SLIDES W10 revision]. You must **read** R code and output and say what it does. The revision lecture lists: data types, vectors and data frames, importing data, user-defined functions, random number generators, packages, logical conditions, and describing data with summary statistics and ggplot2.
Facts marked [R] are standard R behaviour that I know to be correct but are not spelled out in your repo slides.

## Data types [R]
| Type | Example | Note |
|---|---|---|
| logical | TRUE, FALSE (or T, F) | yes/no values |
| integer | 5L | whole numbers (`<int>` in a tibble) |
| double ("numeric") | 3.14 | decimals (`<dbl>` in a tibble) |
| character | "hello", "T" | text, always in quotes |
| factor | levels "Female", "Male" | how R stores a categorical variable |
- `class(x)`, `typeof(x)` and `str(x)` tell you the type.
- `"T"` in quotes is **character**. `T` without quotes is **logical** TRUE.

## Vectors and coercion [R]
- A **vector** holds values of ONE type: `c(1, 2, 3)`.
- If you mix types, R converts everything to the most flexible type. Order: **logical → integer → double → character**.
- `c(TRUE, FALSE, "T")` becomes character: "TRUE" "FALSE" "T".
- `c(TRUE, 2)` becomes numeric: 1 2 (TRUE counts as 1, FALSE as 0).

## Special values [R]
| Value | Meaning | Where it comes from |
|---|---|---|
| NA | missing value | a blank in the data |
| NaN | "not a number" | 0/0, so also FALSE/0 |
| Inf | infinity | 1/0, so also TRUE/0 |
| NULL | nothing at all | an empty object |
- A vector containing Inf and NaN is still a **numeric** vector.
- `mean(x)` returns NA if x contains NA. Use `mean(x, na.rm = TRUE)`.
- Test for missing values with `is.na(x)`, never `x == NA`.

## Data frames [R, SLIDES W1]
- A **data frame** is a table: each column is a vector, all columns have the same length, and different columns can have different types.
- `nrow(df)` = number of rows. `ncol(df)` = number of columns. `dim(df)` = both. **`length(df)` = number of columns** (not rows). `len()` does not exist in R (it is Python).
- `df$age` selects a column. `df[2, ]` = row 2. `df[ , 3]` = column 3. `df[df$age > 30, ]` = rows where age is over 30. Square brackets `[ ]` index. Round brackets `( )` call a function.
- `head(df)` first rows. `str(df)` types. `summary(df)` ranges, counts and NAs.

## Logical conditions [R]
`==` equal, `!=` not equal, `<`, `>`, `<=`, `>=`, `&` and, `|` or, `!` not. `x == y` compares. `x <- 5` (or `x = 5`) assigns. The result of a comparison is a logical vector.

## Random numbers [R, SLIDES W1/W6]
- `rnorm(n, mean, sd)`: n values from a Normal (bell-shaped) distribution.
- `runif(n, min, max)`: n values equally likely anywhere between min and max (uniform).
- `sample(x, size, replace = TRUE)`: draw from x, with replacement.
- `set.seed(123)`: makes random numbers repeatable (reproducible). It must come **before** the random calls. [SLIDES W6: the LLM example put `set.seed` too late, so the code was not fully reproducible.]

## Importing, packages and functions [R, SLIDES W3]
- `read.csv("file.csv")` reads a CSV into a data frame. `load("file.Rda")` loads saved R objects. `write.csv()` saves.
- `install.packages("dplyr")` once per computer. `library(dplyr)` every session.
- A **user-defined function**: `multiply <- function(x, y) { x * y }`. It has a name, arguments, a body and a return value. Why use them: reuse, readability, change in one place.

## The pipe and dplyr [R, SLIDES Lect8]
- `%>%` passes the result on the left into the function on the right ("and then").
- `group_by(rating)` work within each group. `summarise(m = mean(score), n = n())` one row per group. `mutate()` add a column. `filter()` keep rows. `count()` count rows. `inner_join()` keep only rows that match in both tables. `anti_join()` remove the rows that match (used to remove stop words).

## ggplot2 [R]
`ggplot(df, aes(x = a, y = b)) + geom_point()`. Common layers: `geom_point` (scatter), `geom_histogram`, `geom_boxplot`, `geom_bar` (counts per category), `geom_col` (bar heights you give), `geom_smooth` (trend line), `facet_wrap(~group)` (one panel per group).

## Worked example MCQs from the revision lecture [SLIDES W10]
**"Number of rows in myDF?"** A `length(myDF)` B `len(myDF)` C `length[myDF]` D `nrow(myDF)`.
- **D.** `nrow` gives the rows. A gives the number of **columns**. B is Python, not R. C uses square brackets, which index rather than call a function.

**Match x, y, z to their types:**
```
x <- sample(c(T,F), 10, replace = TRUE)
y <- c(x, "T")
z <- x/0
```
Options: character vector, numeric vector, logical vector, alphabet vector, NaN.
- **x = logical vector**: it is drawn from TRUE and FALSE.
- **y = character vector**: adding the text "T" coerces everything to character.
- **z = numeric vector**: TRUE/0 = Inf and FALSE/0 = NaN, which are numeric values. "NaN" is a distractor: it is a value inside z, not z's type. "Alphabet vector" does not exist.

## Traps
- `length(df)` is the number of columns.
- "T" (quotes) is text. T is TRUE.
- NaN is a value, not a vector type.
- `set.seed` after the random numbers does not make them reproducible.

---------------------------------------------------------------------

# CHAPTER 14. Engineering, rich data, EDA, presenting data, LLM tools (Modern Data)

## 14.1 Rich data [SLIDES W2]
- **4 Vs:** Volume (how much), Variety (how many kinds), Velocity (how fast it arrives), Veracity (how trustworthy).
- Kinds of data: structured vs unstructured (tables vs free text, images), temporal vs spatial, human vs machine generated, static vs streaming, public vs private.
- A database is a collection of tables, joined into one rectangular data frame. R connects through DBI/RSQLite and SQL.
- R holds data in memory (RAM), and needs about 2× the raw size. For big data: `bigmemory`, `ff`, `data.table`, parallel computing. This module focuses on small, in-memory data.

## 14.2 Engineering, not hacking [SLIDES W3, W10]
- The revision lecture asks you to "explain the importance of an engineering approach" and "critique given R code".
- NHS COVID case: test results were stored in an old `.xls` format with a row limit (about 65K), and cases past the limit were dropped silently. Lesson: tools have limits; check them.
- In published ML experiments, 22 of 49 papers had demonstrable errors.
- **Reproducible** = the same data and the same code give the same result. **Replicable** = new data gives similar findings.
- **FAIR data:** Findable, Accessible, Interoperable, Reusable.
- **Metadata** = data about data: meaning of each variable, units, valid ranges, date format. Without it you get "mystery data sets" (does 03/04/26 mean 3 April or 4 March?).
- Good code: meaningful names, comments, consistent layout, user-defined functions, no copy-paste repetition, raw data kept read-only, RStudio projects, version control (GitHub).
- **How to critique R code** (checklist): Is it readable (names, comments)? Is it reproducible (`set.seed` first, no hard-coded file paths, raw data untouched)? Is it correct (right function, right column, NAs handled)? Does it check its input (types, missing values, ranges)? Is it repeated where a function would do?

## 14.3 Exploratory data analysis (EDA) [Week 4 lecture NOT in repo; content below is GENERAL plus the revision list]
- The revision lecture asks you to "explain EDA and EDA processes", "understand effective (and less effective) visualisation", "understand an EDA for a new data set" and "interpret your findings".
- **EDA** = getting to know a data set before modelling: its size, variable types, distributions, missing values, outliers, and relationships between variables.
- A typical process: (1) check the size and types (`dim`, `str`); (2) summarise each variable (`summary`, frequency tables); (3) plot each variable (histogram, boxplot, bar chart: Chapter 3); (4) plot pairs (scatter plots, boxplots by group, tables); (5) note quality problems (Chapter 15); (6) write down what you found and what questions it raises.
- Interpreting: describe shape (symmetric or skewed), centre, spread, unusual values, and relationships (direction, strength, form). Say what it means for later analysis (e.g. "right-skewed, so consider the median or a log transform").

## 14.4 Presenting data effectively [SLIDES W6 "Lecture 6: Communicating data analysis"]
- Think first about **who** the audience is and what **question** they need answered. Tools make it easy to "click and viz" without thinking about the purpose.
- Two perspectives (Berinato, 2016):
  - **Conceptual** (focus: ideas; goal: simplify, teach, e.g. an organisation chart) vs **data-driven** (focus: statistics; goal: inform, e.g. revenues over two years).
  - **Declarative** (affirm something: "here is our budget by department") vs **exploratory** (confirm or discover: "did marketing contribute to rising profits?").
- **Tell a story:** start with the question; what must the reader understand or decide; make the main finding easy to see (e.g. a title that states the finding); stay faithful to the evidence; show uncertainty or exceptions if they change the interpretation.
- **Seven visualisation rules [SLIDES]:**
  1. Label variables, units and sources clearly.
  2. Choose scales that represent differences fairly, and explain transformations (e.g. a log axis).
  3. Only connect observations when the connection has meaning (no line between unordered categories).
  4. Where possible, show the uncertainty (e.g. confidence intervals).
  5. Don't break with convention without a very good reason.
  6. Avoid dual y-axes with different scales.
  7. Use colour, annotation and layout to help the intended reader.
- **Three questions to ask when reading any chart [SLIDES]:** (1) what is it trying to show (the narrative)? (2) how are colour, shape, size and perspective used: do they lead or distract? (3) where do the data come from?
- **Shiny:** an R framework for interactive web apps; elements update when the user changes an option (reactivity). Not examined in depth [SLIDES W10].
- Week goal: be able to **critique a chart and suggest improvements**.

**How to critique a chart (exam method):** for each problem: what is wrong → why it misleads or confuses → the fix. E.g. "The y-axis starts at 90, which exaggerates small differences; start it at 0 or state the truncation." "Unordered categories are joined by a line, which implies a trend; use a bar chart." "No uncertainty is shown; add confidence intervals." "Axis has no units; label it."

## 14.5 Using LLM tools for R code [SLIDES W6]
- LLMs (ChatGPT, Claude, Copilot...) can generate, debug and explain R code. GPT = Generative Pre-trained Transformer.
- **Ethics:** follow any assessment rules on LLM use, and **declare** your use. Don't present AI-assisted work as entirely your own.
- **Warnings:** plausible nonsense; bland or irrelevant answers; **stochastic** (different answer each time); new model releases hurt reproducibility. Always check the output.
- **Workflow:** (1) define the task and acceptance criteria; (2) prepare context and write the prompt; (3) inspect the output; (4) test in R on a minimal example; (5) refine and retest; (6) integrate, verify and document.
- **Slide example:** asked for random data with Income, DistanceLondon and Degree (Y/N). The code invented relationships (income falling with distance, doubled for graduates) that were never requested, and placed `set.seed(123)` after some random values had already been generated, so it was not fully reproducible.
- **Tips:** interactive prompts, number the steps, give context ("I'm a beginner"), say the type of output, give constraints, ask it to justify its answer.
- W1 example: a prompt for "normally distributed with negative skew" (a contradiction) returned unskewed data; a good tool should have challenged the prompt.

---------------------------------------------------------------------

# CHAPTER 15. Data quality, missingness, cleaning and imputation

Sources: QDA lec8 slides on data quality [SLIDES], the revision list [SLIDES W10]. The Modern Data Week 5 lecture is **not in the repo**, so the parts marked [GENERAL] are standard knowledge.

## The idea in plain words
Before trusting any result, check that the data are correct and complete. A result from bad data is a bad result.

## What the revision lecture expects [SLIDES W10]
Types of data checking; the concept of missingness (why it is a problem and how to manage it in R); producing a **quality plan**; understanding an R implementation; pros and cons of cleaning strategies **including imputation**.

## Types of problem (with how to spot them)
| Problem | Meaning | Example | How to spot it |
|---|---|---|---|
| Invalid / impossible | cannot be true | attendance −10%, age −3 | `summary()` min/max outside the valid range |
| Implausible | possible but suspicious | age 99 many times | frequency tables, histograms, ask the owner |
| Missing | no value | NA in study_mode | `summary()` NA counts, `is.na()` |
| Hidden missing codes | missing disguised as a number | 99, −999 | spikes at odd values |
| Inconsistent | same thing written differently | "nwp" vs "NWPH", "Male" vs "M" | `table()` of categories |
| Duplicated | same row twice, or an ID used twice | two rows for one id | `duplicated()`, count of unique ids |
| Wrong type | numbers stored as text, codes stored as numbers | group 1/2 as a number | `str()` |
| Cross-variable conflict | values that contradict each other | graduation before enrolment | compare columns |
- [SLIDES] clinical trial example: a negative blood-pressure reduction is possible (BP can rise); age 12 to 99 with many 99s suggests a system default, so ask the owner; centre names "nwp" vs "NWPH" need standardising; log(y) cannot be used if y has negatives.

## Why missingness is a problem [GENERAL, linked to the revision list]
- Fewer rows means less information, wider CIs and less power.
- **Bias:** if the missing people differ from the rest (e.g. low scorers skip the question), results are distorted.
- Many R functions drop or fail on NA (`mean` returns NA; `lm` silently drops incomplete rows).
- Types: **MCAR** (missing completely at random: unrelated to anything), **MAR** (missing at random: related to other observed variables), **MNAR** (missing not at random: related to the missing value itself). MNAR is the most dangerous.
- [SLIDES] missingness itself can be informative.

## Actions and their pros and cons [SLIDES list; GENERAL pros/cons]
| Action | Pros | Cons |
|---|---|---|
| Ignore / leave as NA and report it | honest, simple | some analyses drop rows |
| Delete rows (`na.omit`) | simple | loses data; biased if not MCAR |
| Correct (with the owner's confirmation) | best when the true value is known | needs evidence |
| Replace an invalid value with NA | stops a wrong value distorting results | creates missingness |
| Mean imputation | keeps the mean; keeps the row | shrinks the spread, weakens correlations, can create impossible values (1.5 children) |
| Median imputation | resistant to outliers | same spread problem |
| Regression / model-based imputation | uses other variables | can make data look too certain |
| Multiple imputation | reflects uncertainty | more complex |
- [SLIDES] rules: justify and **document** every choice; keep the original data (never overwrite raw columns); ask the data owner; don't delete values just because they go against your theory; correct or impute only if it makes sense.

## A quality plan (template)
For each variable: **check** (what you test), **finding** (what you saw, with numbers), **action** (what you do), **reason**. Example: "attendance_rate: check range 0 to 100; found min −10; replace with NA because a negative rate is impossible; record the change."

## Outliers [GENERAL]
z-score (beyond about ±3 SDs), boxplot rule (beyond 1.5 × IQR), scatter plots. An outlier can be real: investigate it, don't delete it automatically. An impossible value is an error. ANOVA is not an outlier method.

## How to write it in the exam
Name the **variable**, quote the **number**, say **why** it is a problem, say **what you would do** and **why**.
E.g. "attendance_rate has a minimum of −10, which is impossible for a percentage. I would set it to NA (keeping the original column) and report the change, rather than delete the whole row, because the row's other values are still usable."

---------------------------------------------------------------------

# CHAPTER 16. NLP and text processing [SLIDES: CS5702 Lecture 7 file (Week 8 NLP) and Lect8 recap]

## The idea in plain words
Computers only work with numbers. NLP (natural language processing) turns unstructured text (reviews, tweets, tickets) into structured numbers that a model can use.

## Key terms
- **Corpus** = a collection of texts. **Document** = one text. **Token** = one unit, usually a word.
- **Tasks:** sentiment analysis, named entity recognition (NER: finding names of people, places, companies), translation, summarisation, question answering, speech to text, OCR, classification, chatbots.

## The NLP pipeline [SLIDES]
1. **Pre-processing:** spelling correction, punctuation removal, **stop-word** removal, lower case, **stemming** or **lemmatisation**.
2. **Tokenisation:** split into characters, words, **n-grams** or sentences.
3. **Vectorisation:** turn tokens into numbers.
4. **Modelling:** a machine-learning model learns from the numbers.

## Pre-processing details
- **Stop words:** very common filler words (the, is, of). tidytext has 1,149. Adapt the list to the topic (e.g. "r" is a stop word but matters in an R forum). In Jane Austen, "miss" is a title, not a feeling, so it should be added as a custom stop word.
- **Stemming:** chops word endings by rules. Fast, but can produce non-words (studies → studi) and misses irregular forms (went stays went).
- **Lemmatisation:** returns the dictionary form (went → go, better → good, mice → mouse). More accurate, slower.
- **Regex** (regular expression): a pattern for text. `[0-9]+` = one or more digits.
- Sentence tokenisers can split wrongly on abbreviations ("Dr.") and email addresses, so check the output.

## N-grams
- An **n-gram** is N neighbouring tokens. Bigram = 2, trigram = 3.
- X words give **X − (N − 1)** n-grams. 6 words: 5 bigrams, 4 trigrams.
- A bigram language model predicts the next word from the previous one: P(w2 | w1).

## Vectorisation: five ways to turn words into numbers [SLIDES Lect8]
| Method | How | Problem / strength |
|---|---|---|
| Label encoding | one number per word (email = 1) | invents an order words don't have. Good only for ordered categories (sizes, grades) |
| One-hot encoding | a 1 in the word's own column, 0 elsewhere | very long and mostly zeros; no meaning (help and assist are as different as help and banana); new words have no column |
| Bag of words | how often each word appears in a text | ignores word order |
| TF-IDF | counts, but rare words weigh more and common words less | highlights distinctive words |
| Word embeddings (Word2vec, GloVe, FastText) | short learned lists of 50 to 300 numbers; similar words get similar numbers | captures meaning: king − man + woman ≈ queen |
- Embeddings put opposites close together (good·bad similarity 0.80), because they appear in the same sentences. **Embeddings alone do not know positive from negative**; sentiment needs a lexicon or labelled data.
- **Word2vec** is a two-layer neural network that learns vectors from neighbouring words. **CBOW:** context words predict the target word (faster, better for frequent words). **Skip-gram:** the target word predicts its context (works with less data, better for rare words). Not examined in depth (advanced text processing is excluded [SLIDES W10]).

## Supervised learning for text [SLIDES]
- **Regression** predicts a number (house price). **Classification** predicts a class (grade, ticket priority, sentiment).
- Labelled data (X = features, Y = target), split into **train (70%)** and **test (30%)**. The model learns on train and is evaluated on unseen test rows.
- **ML life cycle:** data retrieval → preparation (wrangling, feature extraction/engineering, scaling and selection) → modelling → evaluation and tuning → deploy. Most of the time goes into preparing the data. For text, feature engineering = vectorisation.
- IT ticket pipeline: data acquisition → text cleaning → pre-processing → vectorisation → build model → evaluation (predict priority High/Medium/Low).
- LLMs use the same ideas at huge scale (tokenisation, embeddings, attention / Transformer). Not examined in depth.

## Tidy text in R [SLIDES]
- One token per row. `unnest_tokens(word, text)` splits into words, lower-cases them and removes punctuation.
- `anti_join(stop_words)` removes stop words. `count(word, sort = TRUE)` word frequencies. `ggplot` for a bar chart.
- **Word clouds:** a quick first impression, but sizes are hard to compare and long words look more important. **Bar charts** show exact counts.
- Base R string functions: `paste`, `substr`, `grepl`, `strsplit`, `nchar`, `adist`.

## How to write it in the exam
"Before analysis the text is tokenised into words, lower-cased, and stop words are removed, so that frequent but meaningless words do not dominate the counts. Lemmatisation would reduce words to their dictionary form, so 'went' and 'go' are counted together."

---------------------------------------------------------------------

# CHAPTER 17. Sentiment analysis [SLIDES: CS5702 Lect8]

## The idea in plain words
**Sentiment analysis** (opinion mining) finds the feeling in a text: positive, neutral or negative. Businesses use it for product reviews, brand monitoring on social media and customer service. The revision lecture says you must **explain** it and **interpret the results** of one.

## Three kinds of sentiment score [SLIDES]
1. **Label:** one label for the whole text (positive / neutral / negative).
2. **Polarity:** each word +1, 0 or −1 (the **Bing** lexicon: positive or negative).
3. **Intensity:** each word gets a strength, e.g. −5 to +5 (the **AFINN** lexicon: catastrophic −5, terrible −3, good +3, outstanding +5).

## Approaches [SLIDES]
Lexicon-based (dictionary-based, corpus-based), machine learning (e.g. Naive Bayes, SVM, neural networks), hybrid, other (aspect-based, transfer learning). The two in the lecture: lexicon-based and machine learning.

## Lexicon-based: how it works [SLIDES]
A **lexicon** is a list of words, each with a sentiment score.
1. Split the text into words. 2. Look up each word. 3. Add the scores (words not in the lexicon count as 0). 4. Label: total above 0 = positive, below 0 = negative, 0 = neutral.
- "Amazing product, worth the money!" → amazing +4, worth +2 → **+6, positive**.
- Dictionary-based lexicons grow from a few known words using synonyms and opposites. Corpus-based lexicons learn scores from how words appear together in a large collection.

## Where the lexicon goes wrong (the slides' four examples)
| Review | Lexicon words | Score | Lexicon says | Truth | Why it fails |
|---|---|---|---|---|---|
| "Not bad at all." | bad −3 | −3 | negative | positive | **negation**: "not" flips "bad" |
| "Great, it broke after one day." | great +3, broke −1 | +2 | positive | negative | **sarcasm** |
| "The camera is great but the battery is terrible." | great +3, terrible −3 | 0 | neutral | mixed | **two opinions** on two parts |
| "Do not buy." | none | 0 | neutral | negative | **no sentiment words** but clearly negative |

## Pros and cons [SLIDES]
| | Lexicon-based | Machine learning |
|---|---|---|
| Advantages | easy to access (many free lexicons); cheap; **no training data needed** | can learn sarcasm, irony and negation; no hand-made lexicon; fast once trained; usually more accurate |
| Disadvantages | misses sarcasm, negation, irony, grammar and spelling mistakes; **domain-dependent** (a word gets the same score in every context); open to human bias; time-consuming to build by hand | needs a large (or small but high-quality) **labelled** data set; noise (emojis, slang) reduces accuracy; higher costs (labelling and computing) |
- Machine learning = supervised learning: reviews are X, the sentiment label is Y, vectorise with embeddings, train on 70%, test on 30%, predict new reviews.

## Which approach? [SLIDES]
| Situation | Choose | Why |
|---|---|---|
| No labels, need a quick overview of 1,000 comments today | lexicon | fast, free, no training data |
| 50,000 labelled tweets full of sarcasm and slang | machine learning | labels exist; it can learn sarcasm |
| Six 200-year-old novels, no labels | lexicon | no labels; but check which words drive the score |

## Sentiment in R [SLIDES]
- Three lexicons in tidytext: **AFINN** (−5 to +5, 2,477 words), **Bing** (positive/negative, 6,786 words), **NRC** (yes/no for positive, negative and 8 emotions: anger, anticipation, disgust, fear, joy, sadness, surprise, trust).
- Workflow: `unnest_tokens` → `inner_join(get_sentiments("bing"))` (keeps **only** words in the lexicon: in Jane Austen about 52,000 of 725,000 words, 7%) → `count(book, index = linenumber %/% 80, sentiment)` → `pivot_wider` → `mutate(sentiment = positive − negative)` → ggplot bar chart per 80-line section.
- Reading the chart: each bar = net sentiment of 80 lines; above 0 = more positive. Most sections of the novels are positive (71% to 86%).
- **Always check which words drive the score.** "miss" was the top "negative" word (1,855 times) but is a title ("Miss Bennet"). Fix: add it as a custom stop word.
- Comparison word cloud: positive and negative words in one cloud.

## How to interpret a sentiment result (exam method)
1. **Say what it measures:** the balance of positive and negative words in each text, using a lexicon. It measures wording, not true satisfaction.
2. **Describe the pattern** with numbers (does it rise with the ratings? which groups?).
3. **Judge agreement:** direction, size, consistency. Note that a mean by group hides the spread inside each group.
4. **Check the data:** group sizes (small groups give unreliable means), missing values, odd values.
5. **Limitations:** negation, sarcasm, mixed opinions, domain words ("miss", "cheap"), words not in the lexicon count as 0 (only about 7% matched in Austen), longer texts get bigger totals if scores are summed, slang and emojis.
6. **Improvements:** check top contributing words, custom stop words, handle negation (bigrams such as "not bad"), normalise by length, compare lexicons, use a labelled machine-learning model, test the association formally (e.g. Spearman correlation, because the rating is ordinal [GENERAL]).

---------------------------------------------------------------------

# CHAPTER 18. PCA and autoencoders [Week 10 lecture NOT in repo: GENERAL only]
- Note: PCA is **not** in the revision lecture's topic list, so it is probably lower priority. Check with your lecturer.
- **Dimensionality reduction:** describe many variables with fewer new ones.
- **PCA (principal component analysis):** creates new uncorrelated variables (**principal components**) that are combinations of the original ones. PC1 captures the most variance, PC2 the next most, and so on. Scale the variables first if they are in different units.
- Choose how many components with the **proportion of variance explained** or a **scree plot** (look for the "elbow").
- **Autoencoders:** neural networks that compress the data into a small code and reconstruct it. A non-linear version of the same idea.

---------------------------------------------------------------------

# CHAPTER 19. The exam and how to get top marks in Section B

## Exam structure [SLIDES: ExamIntro and W10 revision]
- 2 hours, closed book, unseen questions, WiseFlow locked-down browser on a laptop.
- **Section A:** about 15 to 20 MCQs (the two sources differ), each worth 1 to 4 marks, no penalty for wrong answers, 4 or 5 options or "link items from two lists". Breadth, covers QDA and Modern Data. **You must pass Section A.** Passing guarantees at least **C−**.
- **Section B:** one data-analysis question with **6 sub-questions**, graded F to A*. You get given data, code and outputs; you provide **interpretation and insight**. "Like a mini coursework: **quality check, clean, EDA, model and text analysis**." Work in question order. Your final grade is the higher of C− and your Section B grade (if you pass A).
- You will **not** write code, do new calculations or calculate stats by hand. Not examined in depth: Shiny, word embeddings, LLMs, machine learning.
- The exam "has changed since 2024", so the Jan 2025 paper is a guide, not a template.

## What the examiners say gets marks [SLIDES]
1. **Explain the reasons** for your answers. Explain your **assumptions**.
2. **Read the question at least three times.** Check the verb: *list, describe, compare, discuss, critically evaluate*. Highlight key phrases.
3. **Give what is asked for**, not what you hoped for.
4. **Allocate time by marks** (10% of marks ≈ 5 minutes plus a margin). Section B word guidance is given per sub-question (e.g. 50 to 150 words for 10 marks; 100 to 250 for 20 marks).
5. **Quality, not quantity.**
6. For longer questions, plan and make rough notes. If short of time, **outline** the rest of the answer (you can still get credit).
7. Questions test **reasoning, understanding, comparing, planning and problem solving**. "It is not our intention to trick you."
8. Model answers are **not** provided: the lecturer says they encourage "parroting". So there is no official answer key; the guidance below is built from the lecturer's stated criteria.

## What an A-grade answer does (built from the criteria above)
- **Specific:** names the variable, quotes the number from the output ("attendance_rate min −10"), not "there are some errors".
- **Explains why:** every point has a "because".
- **Interprets in context:** says what the result means for the real question ("female students scored about 9 points higher on average"), not only "p < 0.05".
- **Uses correct statistical language** (see the "How to write it" boxes in each chapter).
- **Is cautious and balanced:** "evidence of", "associated with", not "proves" or "causes". Mentions limitations and assumptions.
- **Connects parts:** e.g. links a data-quality problem found earlier to a doubt about the model later.
- **Suggests concrete next steps** where asked (a check, a better plot, a better model).
- **Matches the verb:** "describe" = what you see; "explain" = why; "discuss / critically evaluate" = strengths, weaknesses and a judgement.
- **Matches length to marks**, using the word guidance.

## Sub-question templates
- **Describe the data:** rows × columns; each variable's name, type and meaning; ranges and typical values; category counts and balance; missing values; relationships; one sentence of overall context.
- **Data quality problems:** for each: variable, number, why it is a problem, what you'd do (Chapter 15).
- **Further checks:** by variable: ids unique and complete; category labels consistent; hidden codes; impossible or implausible values; rounding patterns; duplicates; units and definitions in the metadata; cross-variable logic; outliers; whether the sample is representative; why data are missing.
- **Interpret a test:** what is compared; what the plot shows; statistic, p-value and CI with direction; significant or not; how big; assumptions; caveats (not causal, not adjusted for other variables).
- **Judge a model:** response and predictors (types); why this model type; what each coefficient means (sign, size, p-value); fit (R²); diagnostics; what is questionable.
- **Diagnostics:** for each plot: what you see, what it means, how to improve.
- **Text / sentiment analysis:** what it measures, the pattern, agreement, data checks, limitations, improvements (Chapter 17).

## Worked example: sentiment sub-question [SLIDES W10 example Section B question, "QB.6", salesDF]
Note: this is an example from the revision lecture, not from the Jan 2025 paper. If it turns out to be part of a specimen paper you want to save for a timed test, skip this box.

Output: mean sentiment by rating (1 to 5): 1 → −0.89 (n = 9), 2 → −0.54 (n = 13), 3 → 0.32 (n = 22), 4 → 1.43 (n = 60), 5 → 2 (n = 95), NA → 2 (n = 1). Total 200 reviews.

Points an A-grade answer would make:
- **What it measures:** a lexicon-based score of each review's wording: positive words count +, negative words −, summed per review. It measures the tone of the words, not satisfaction directly.
- **Agreement:** the mean score rises steadily with the rating (−0.89, −0.54, 0.32, 1.43, 2.00), negative for ratings 1 and 2 and positive from 3 upward. So the scores agree with the ratings **in direction** at the group level.
- **But:** these are **means**; they hide the spread within each group, so individual reviews may disagree (a 1-star review with a positive score). No correlation or test is reported, so the strength of agreement is not quantified. Rating is ordinal, so a rank-based measure would suit [GENERAL].
- **Data checks:** groups are very unbalanced (95 five-star vs 9 one-star), so low-rating means rest on few reviews and are less reliable. One review has a **missing rating** (NA), a data quality issue to investigate. Means are rounded to 2 decimals.
- **Limitations of the lexicon:** negation ("not bad"), sarcasm ("great, it broke"), mixed opinions, domain-specific words, words not in the lexicon count 0, longer reviews get bigger totals.
- **Improvements:** inspect the words that drive the scores, add custom stop words, handle negation with bigrams, normalise by review length, compare with another lexicon, or train a model on the labelled ratings.

The other revision-lecture examples (QB.2, QB.3: data quality problems and further checks for studentDF, 10 and 20 marks) come from the Jan 2025 paper, which you are saving for the end.


# CHAPTER 20. Practice question bank with explanations

Each answer gives the reason, and why the other options are wrong. The chapter number tells you where the idea is taught.

## 20.1 Lecturer practice set 1 (you scored 10/10)
1. Diamond weight (g), suitable plots: **histogram, boxplot**. Weight is continuous. Pie and bar charts are for categories. (Ch 3)
2. Diamond weight, measure of location: **median, mean**. SD and IQR measure spread, not location. (Ch 2)
3. Eye colour, describe it: **tabulate the data**. Variance and median need numbers. (Ch 2)
4. Tea or coffee, CI for the proportion: **prop.test()**. t.test is for a mean; summary() gives no CI. (Ch 6)
5. Diamond weight, CI for the mean: **t.test()**. (Ch 6)
6. "Bigger sample, wider CI": **False**. Bigger n gives a smaller SE and a narrower CI. (Ch 6)
7. Pasta labelled 0.5 kg, 30 packets, "lighter than 0.5 kg?": **t.test()** (one-sample, H1: μ < 0.5). (Ch 7)
8. When a CI rather than a test: **to estimate a range of plausible values for a parameter**. A test is for a specific claim. (Ch 6)
9. p = 0.03, α = 0.05: **if H0 is true, there is a 3% probability of a result this extreme or more**. Not "3% chance H0 is true", not "97% chance H1 is true"; p says nothing about effect size. (Ch 7)
10. Huge study, p < 0.001, d = 0.05: **significant but may not be practically meaningful**. Not an error: large samples detect tiny effects. (Ch 7)

## 20.2 Lecturer practice set 2
1. Study hours (number) by course (3 levels), select all: **A side-by-side boxplots, C histogram per course**. B pie chart of hours shows no course. D counts students per course, not hours. E is per student ID, not by course. (Ch 3)
2. Preferred drink, select all: **A frequency table, B proportions, C bar chart**. D mean and E boxplot need numbers. (Ch 2, 3)
3. prop.test, 130/200, CI (0.581, 0.714), TRUE: **C repeated surveys: about 95% of intervals contain the true proportion**. A: the CI is not about the people. B: 0.65 is only an estimate. D: 99% would be wider. E: true but useless; the sample proportion is already 0.65 and the CI is about the population. (Ch 6)
4. CI width, select all TRUE: **A 99% wider than 95%, B larger n narrower, E larger SD wider**. C and D are the reverse. (Ch 6)
5. t.test, claim 3, p = 0.0252, CI (3.10, 4.50), TRUE: **B reject at α = 0.05; agrees with the CI, which does not contain 3**. A: p is not P(H0 true). C: 0.0252 > 0.01, so do not reject at 0.01. D: a t-test does not test Normality. E: p is not the probability that the mean is 3.8. (Ch 7)
6. 40 CS students and 45 different Maths students, compare means: **B two-sample (independent groups) t-test**. A paired is for the same people twice. C chi-squared is for counts. D is for a proportion. E one-sample compares one group with a fixed value. (Ch 7)
7. Attended (yes/no) × passed (yes/no), select all: **A 2 × 2 table, B chi-squared test of independence, C H0: independent**. D t-test and E ANOVA need a numerical response. (Ch 8)
8. Course (3) × drink (2), X² = 9.21, df = 2, p = 0.01, TRUE: **A evidence of an association at α = 0.05**. B: association is not causation. C: p is not P(independent). D: df = 2 means (3−1)(2−1), so 3 × 2, not 2 × 2. E: the test does not give the size (use Cramér's V or an odds ratio). (Ch 8)
9. Caffeine (number) for 3 courses, select all: **A lm(caffeine ~ course), B one-way ANOVA, C each course compared with a reference course**. D: chi-squared is for counts. E: a categorical explanatory variable is fine in a linear model (dummy variables). (Ch 10)
10. Score, course (3), GPA (number), select all: **A lm(score ~ course + GPA), B one categorical + one numerical explanatory, C compare models with and without course**. D: chi-squared cannot use a numerical score. E: numbers are fine as explanatory variables. (Ch 10)

## 20.3 Week 10 practice set
1. Loan status (Paid/Defaulted) with age and employment: **loan status is the dependent variable; logistic regression**. Binary response. (Ch 12)
2. Iris (`Sepal.Width` num, `Species` factor): **histogram for sepal width and a pie chart for species**. A scatter plot needs two numerical variables; pie charts are not for numbers. (Ch 3)
3. Heights, mean 142, SD 10: **t.test can compute the CI for the mean**. prop.test is for proportions; shapiro.test checks Normality; no claim is given, so H0/H1 cannot be written. (Ch 6, 7)
4. Blood pressure (number) with age, treatment, weight: **numerical response, mixed explanatory: linear regression**. Logistic needs a categorical response. (Ch 12)
5. Apples by fertiliser A/B/C, FALSE statement: **"one single t.test can test the three fertilisers"**. A t-test compares two means; use ANOVA. (Ch 10)
6. Ozone ~ rad + temp + wind, TRUE: **temp has a positive effect** (+1.65, p = 2.4e-09). R² is 60.6%, not 54%. Wind is negative (−3.34). The F-test p < 2.2e-16, so the model is significant. (Ch 11)
7. Campaign A/B × upgrade, X² = 2.82, df = 1, p = 0.093: **"campaign and upgrade were independent"** by elimination. Not significant, so not "a significant relationship". Expected counts all above 5 (smallest 22.5), so Fisher is not needed. A t-test is wrong for counts. The wording overstates the evidence ("no evidence of association" is the precise phrase); ask your lecturer. (Ch 8)
8. Larger sample, same confidence: **narrower**. (Ch 6)
9. Success rate 35%, new sample 45%, "did it increase?": **H0: p = 0.35, H1: p > 0.35**. H0 holds the old value; the sample value never goes in a hypothesis. (Ch 7)

## 20.4 Revision-lecture example MCQs [SLIDES W10]
- Rows of myDF: **nrow(myDF)**. (Ch 13)
- Match x, y, z types: **x logical, y character, z numeric**. (Ch 13)
- Theatre: drinks vs snacks spending, n = 20, r = 0.040, t = 0.171, df = 18, p = 0.866, 95% CI (−0.41, 0.47). BEST explanation: **E "we cannot be confident the correlation isn't zero because the CI is −0.4 to +0.47"**.
  - A: the correlation is not strong (0.04 is near 0), and p is not "confidence".
  - B: "high confidence p ≈ 0.86" misreads the p-value: a large p means no evidence, not high confidence.
  - C: p > 0.05 is **not** significant, so "highly significant" is wrong.
  - D: significance is judged by the p-value, not "t > 0.05".
  - E is right: the CI contains 0, matching p > 0.05. (Ch 7, 9)

## 20.5 Topic 2 quiz (the first quiz you took)
1. 54% of 400 sampled voters: **a sample statistic (p̂)**.
2. Open homepage poll, 12,000 replies: **voluntary response bias** (not sample size).
3. n from 100 to 400: **SE is cut in half** (√4 = 2).
4. CLT, large samples from a skewed population: **the sampling distribution of x̄ is approximately Normal, centred at μ** (not assessed).
5. n = 64, x̄ = 240, s = 16, z = 1.96: **(236.08, 243.92)**. SE = 2, margin 3.92.
6. 95% CI (28.4, 33.6): **about 95% of intervals built this way contain the true mean**.
7. 90% to 99%: **wider, because the critical value increases**.
8. Why t for n = 15: **heavier tails to allow for the extra uncertainty of estimating σ with s** (t is wider, never narrower).
9. Claim 50, CI (44.2, 48.6): **evidence against the claim, because 50 is outside the interval**.
10. Halve the margin of error: **multiply n by 4**.


# CHAPTER 21. TRAP BANK (situation → slip → check → correct)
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
38. `length(df)` → "number of rows" → it is the number of columns; rows = `nrow(df)`.
39. "T" with quotes → "logical" → it is character text.
40. x/0 → "NaN vector" → Inf and NaN are numeric values; the vector is numeric.
41. `set.seed` placed after the random numbers → "reproducible" → it must come first.
42. Lexicon sentiment of "Not bad at all" → "negative" → negation; the lexicon only sees "bad".
43. Sentiment means agree with ratings → "the method is accurate" → group means hide individual disagreements; check spread, group sizes, top words.
44. Embeddings → "they know positive from negative" → good and bad have close vectors; sentiment needs a lexicon or labels.
45. Label encoding for words → invents an order; one-hot has no meaning; embeddings capture meaning.
46. Large p-value → "high confidence in the result" → a large p means no evidence against H0.
47. Correlation CI contains 0 → "significant" → not significant; cannot rule out zero correlation.
48. Chart critique → "it looks bad" → name the problem, why it misleads, and the fix.
49. LLM-generated code → "it runs, so it is right" → check assumptions it invented, reproducibility, and declare its use.

Before submitting any MCQ: name the variable types, name the goal, pick the tool from the tables, then check each wrong option and say why it is wrong.

---------------------------------------------------------------------


# Coverage and gaps (honest list)

**Sources checked line by line for this guide:** QDA lectures 1 to 5, 7, 8 and 9 (slide text), the Week 2 extension, the CS5702 Week 1, 2, 3 and 6 lectures, the NLP lecture, the sentiment lecture (Lect8), the Week 10 revision lecture, the exam intro, your three practice sets, and the revision-lecture example questions. Numbers in Chapters 9 to 12 (cars, decay, ablation R² 0.26 → 0.73, VIF, AIC, odds ratios 0.42 and 0.79) were re-checked against the slide text.

**Still NOT in the repo (so marked [GENERAL] in the guide):**
- Modern Data **Week 4: EDA and visualisation** (Chapter 14.3).
- Modern Data **Week 5: data quality, cleaning and imputation** (the QDA lec8 data quality slides are used; Chapter 15).
- Modern Data **Week 10: PCA and autoencoders** (Chapter 18; not on the revision topic list).
- QDA revision lecture and any QDA topic guidance ("CS5701 will provide additional guidance" [SLIDES W10]).
- Images inside slides (charts, the "worst chart" examples) could not be read as text.

**Kept back on purpose:** the Jan 2025 practice paper, for your final timed test.
