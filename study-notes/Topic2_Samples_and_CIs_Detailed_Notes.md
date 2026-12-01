# Topic 2 (redo): Samples and Confidence Intervals - detailed notes

Tags: [SLIDES] = from lect-2 slides. [GENERAL] = general knowledge, not in the slides.
This file is updated as lessons are taught. Lessons done so far: 2A, 2B, 2C, 2D.

---------------------------------------------------------------------

## 2A. Three words that sound alike

Analogy: taste one spoonful (sample) to judge a whole pot of soup (population).

| Word | Meaning | Example |
|---|---|---|
| **Parameter** | the TRUE value for the whole population. Unknown. | real % of all 2 million voters; "the true average sleep of all students" |
| **Statistic / estimate** | a number CALCULATED from the sample | 54% of the 400 surveyed; mean sleep 6.8 h from 50 students |
| **Confidence level** | how reliable the METHOD is. CHOSEN by you, not calculated from data. | 90%, 95%, 99% |

- Clue words: "true", "real", "all" -> parameter. "Sample", "survey found" -> statistic.
- A statistic is used to estimate a parameter.
- [SLIDES] Inferential statistics = using a sample to say something about the population.
- Symbols [GENERAL]: parameter = mu (mean), pi or p (proportion). Statistic = x-bar (mean), p-hat (proportion).

**Exam wording:** "A statistic is calculated from a sample and used to estimate the population parameter. The confidence level is chosen by the analyst and describes the reliability of the method."

**Quiz trap (Q1):** 54% from a sample is a statistic, NOT a confidence level.

---------------------------------------------------------------------

## 2B. Standard error (SE): how much does the sample mean wobble?

One sentence: a sample mean changes from sample to sample; a bigger sample makes it change less.

- **SE = s / sqrt(n)**
  - s = sample standard deviation (original units), n = sample size.
  - Order: square-root n FIRST, then divide.
- The word "standard error" is [GENERAL]. The slides only show s/sqrt(n) inside the CI formula.

Worked example, s = 10:

| n | sqrt(n) | SE |
|---|---|---|
| 4 | 2 | 5 |
| 16 | 4 | 2.5 |
| 100 | 10 | 1 |

- Quadruple n (x4) -> SE halves, because sqrt(4) = 2.
- Student's own check: s = 12; n = 9 gives SE 4; n = 36 gives SE 2.
- **Margin of error = multiplier x SE.** So when SE halves, the margin of error halves.
- To HALVE the margin of error you must MULTIPLY n BY 4 (n = 100 -> 400). To cut it to a third you need n x 9.
- Reason in one sentence: "the margin of error is proportional to 1/sqrt(n)".
- **Wrong moves:** halving n makes the SE bigger (wider interval). Doubling n does NOT halve the SE (it divides it by sqrt(2), about 1.41). Adding a fixed 100 people does not halve it either.

**Same idea for a proportion** [SLIDES formula]: p +/- z x sqrt(p(1-p)/n). The margin again shrinks with sqrt(n), so halving it needs 4 x n.

---------------------------------------------------------------------

## 2C. What does "95%" really mean?

One sentence: the 95% describes how often the METHOD works, not the people in your data.

Analogy: an archer hits the target 95 times in 100. You can't tell whether one arrow hit, but you trust the record.

Small numbers: 100 researchers each build a 95% CI from their own sample. About 95 intervals contain the true value; about 5 miss it. You don't know whether yours is one of the 5.

**Correct wording (exam):** "If we repeated the sampling many times, about 95% of the intervals constructed this way would contain the true population mean."

[SLIDES] also use the informal "we are 95% confident that the true value lies in the interval". That is fine as shorthand. Use the repeated-sampling wording for a "why" mark.

**Three wrong readings:**
1. "95% of the people/data lie inside the interval." Wrong: a CI is about the MEAN, not individuals.
2. "There is a 95% chance the SAMPLE MEAN is in the interval." Wrong: the sample mean is the exact centre of its own CI, so it is 100% inside.
3. "95% of the sample data lie in the interval." Wrong for the same reason as 1.

**The sample mean is always in the middle:** CI = x-bar +/- margin. Check: CI (6.2, 7.4) -> (6.2 + 7.4) / 2 = 6.8 = sample mean. So you can recover the mean as (lower + upper)/2 and the margin as (upper - lower)/2 = 0.6.

---------------------------------------------------------------------

## 2D. What makes the interval wider or narrower?

**General CI for a mean [SLIDES]:**

    CI = x-bar +/- multiplier x s / sqrt(n)
       = (x-bar - multiplier x s/sqrt(n), x-bar + multiplier x s/sqrt(n))

multiplier = z (1.96 for 95%) for large samples, or t(alpha/2, n-1) for small samples.
In R: qnorm(0.975) = 1.96; qt(0.975, df) for t, with df = n - 1.

The width is 2 x multiplier x s / sqrt(n). So it depends on three things: the multiplier (confidence level, and z vs t), s (the spread of the data), and n.

### Everything that changes the width

| Change | What happens to the interval | Why |
|---|---|---|
| Higher confidence (90% -> 95% -> 99%) | WIDER | bigger multiplier. More certainty is bought with a vaguer range. |
| Lower confidence (99% -> 90%) | NARROWER | smaller multiplier |
| Bigger sample n | NARROWER | SE = s/sqrt(n) gets smaller |
| Smaller sample n | WIDER | SE gets bigger; also t is bigger than z |
| More spread in the data (bigger s) | WIDER | SE gets bigger |
| Less spread (smaller s) | NARROWER | SE gets smaller |
| Use t instead of z | WIDER | t multiplier is larger than z |
| Same data, same level, same n | SAME WIDTH | nothing changed |

- The CENTRE (x-bar) does NOT move when you change the confidence level. Only the width changes.
- [SLIDES] poll question: "What happens to the CI width when (a) larger sample, (b) higher confidence level?" Answer: (a) narrower, (b) wider.
- Trade-off: narrow = precise but less sure; wide = more sure but less informative.

**Small numbers**, mean 50, SE = 1:

| Confidence | z multiplier | Interval |
|---|---|---|
| 90% | about 1.64 [GENERAL] | (48.4, 51.6) |
| 95% | 1.96 [SLIDES] | (48.0, 52.0) |
| 99% | about 2.58 [GENERAL] | (47.4, 52.6) |

### Corner cases (high confidence combined with other changes)
- High confidence AND small n: the widest intervals. Both the multiplier and SE are big.
- High confidence AND large n: the interval can still be reasonably narrow, because the big n shrinks the SE.
- Low confidence AND large n: the narrowest. Smaller multiplier and smaller SE.
- If a question changes TWO things in opposite directions (e.g. higher confidence but larger n), say "cannot tell without numbers: the higher confidence widens it, the larger n narrows it".

---------------------------------------------------------------------

## When to use t and when to use z (for a MEAN)

**[SLIDES] rule:** t is used instead of the normal (z) when the sample is small (n < 30). t gives bigger intervals. t and z are already similar at df = 5 (as shown on the slide plot).

| Situation | Multiplier |
|---|---|
| Small sample (n < 30) and s is estimated from the sample | **t** with df = n - 1 |
| Large sample (n >= 30) | z (1.96 for 95%); t gives nearly the same answer |
| Proportion (needs np > 5) | z |
| Data not close to Normal and sample is small | bootstrap, or be cautious |

**Why t [GENERAL for the explanation]:** we don't know the true population SD, so we use the sample s. With a small sample, s is a shaky estimate. t is the more cautious multiplier (heavier tails) to allow for the extra uncertainty, so it is larger than z and the interval is WIDER.

**Slide numbers:**
- Rivets: n = 12, x-bar = 4.1375, s = 0.344. df = 11, t = 2.20. CI = 4.138 +/- 2.20 x 0.344/sqrt(12) = 4.138 +/- 0.2178 = **(3.92, 4.36)**. In R: `t.test(shear, conf.level = 0.95)`.
- n = 30, x-bar = 30.969, s = 18.36: with z = 1.96 the CI is (24.4, 37.5); with t (df 29, t = 2.05) it is (24.1, 37.8). t is slightly wider.

**Pitfalls**
- "t gives narrower intervals to compensate for a small sample" is WRONG. t is never narrower than z.
- As n grows, df grows, t decreases and gets close to z (the two curves almost coincide).
- The slide wording ("n < 30") is a rule of thumb, not a sharp boundary.

---------------------------------------------------------------------

## Using a CI to check a claim [SLIDES / consistent with Topic 3]

- Claimed value INSIDE the 95% CI -> the data are consistent with the claim; we cannot rule it out. (Do NOT say "the claim is the same / proved".)
- Claimed value OUTSIDE the 95% CI -> evidence against the claim (at the 5% level).
- Example: claim 50 hours, CI (44.2, 48.6). 50 is outside, so the data give evidence against the claim. "Close to" 48.6 does not matter; it is inside or outside.

---------------------------------------------------------------------

## Non-Normal data: bootstrap [SLIDES]

1. Resample with replacement from your data, same size as the original.
2. Compute the statistic (e.g. mean) for this resample.
3. Repeat many times (e.g. 1000).
4. Take the 2.5th and 97.5th percentiles of these statistics as the 95% CI.

Bootstrap is non-parametric: it does not assume a specific distribution.

---------------------------------------------------------------------

## Sampling and bias [GENERAL, not in slides]

- A **random sample** gives every member a chance of being chosen, so it tends to represent the population.
- **Voluntary response bias:** people choose to respond (e.g. an open web poll). Self-selected people are usually not typical. A very large biased sample is still unreliable; size does not fix bias.
- A bigger sample reduces random error (SE), not bias.
- 400 randomly chosen voters out of 2 million is plenty to estimate a proportion well. The population size barely matters.

## Central Limit Theorem [SLIDES week-2 extension: NOT assessed]
- Averages from many large random samples are approximately Normal, centred on the population mean, even if the population is skewed.
- Slide 38 says the CI can rely on Normal data "or the sample being large enough for the CLT to help".
- Individual samples do NOT become normal. It is the sampling distribution of the mean.

---------------------------------------------------------------------

## Recall aids ("what comes for what")

- Statistic = Sample (both start with S). Parameter = Population (both start with P).
- Confidence level = chosen. Statistic = calculated.
- Bigger n -> smaller SE -> NARROWER. Higher confidence -> bigger multiplier -> WIDER.
- To halve the margin, x4 the sample.
- Centre of the CI = sample mean.
- t = small n, wider. z = large n, 1.96.
- CI is about the MEAN, not about individuals.
- Inside the CI = cannot rule out. Outside the CI = evidence against.

## Quiz record (Topic 2 redo)
- Original quiz misses: Q1 (statistic vs confidence level), Q3 and Q10 (n and SE / margin), Q6 (meaning of 95%), Q7 (confidence and width), Q8 (what t does).
- Redo answers so far: 2A 3/3 (Q2 wording tightened). 2B 3/3 (Q3 needed one hint: x4 sample). 2C 3/3 (Q1 reason needed a hint: the mean is the centre). 2D 3/3.
