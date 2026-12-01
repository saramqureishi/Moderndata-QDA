# Lecture 9 notes: logistic regression and choosing a model

Everything is from the Lecture 9 slides unless marked **[GENERAL]** (standard knowledge, not from the slides).

## 1. Why this lecture exists
Earlier models had a continuous response. Linear regression needs constant variance, Normal errors and independent errors. Some responses can never satisfy this: counts, proportions, **binary** (yes/no, 1/0), time-to-event. This lecture covers the binary case.
Real-world examples in the slides: credit risk, churn, post-operative complication risk, return business, trash-ball (making a shot).

## 2. Running example: trash-ball
Response `shot.made` (1 = in the bin, 0 = missed). Explanatory: `distance` (numerical), `Orientation` (narrow/wide), `hand` (bad/good).

## 3. Why linear regression fails for a binary response
P(Y=1) = b0 + b1 x can go below 0 or above 1. Fix: model the **logit** (log-odds):
`logit(P) = log( P / (1 - P) )`, where P/(1-P) is the **odds**. Model: `logit(P(Y=1)) = b0 + b1 x1 + ... + bk xk`.
[GENERAL] Odds of 1 means P = 0.5. Odds of 3 means P = 0.75.

## 4. GLM framework
1. Random component: the error structure (binomial for binary).
2. Systematic component: the linear predictor eta = b0 + b1 x1 + ...
3. Link function: g(mu) = eta (logit for logistic regression).
R: `glm(y ~ x1 + x2, data = d, family = binomial)`.

## 5. Reading the output
- Deviance residuals: a measure of fit.
- Coefficients: estimate, std. error, **z value** (Wald z), `Pr(>|z|)`. The p-value tests "this coefficient = 0".
- A coefficient is the change in the **log-odds** per +1 in x (or for a category versus the reference level).

Trash-ball: intercept 1.9966 (p=0.00017); Orientation wide 0.4708 (p=0.124); distance -0.8667 (p=5.84e-09); hand good 0.4630 (p=0.131). Only distance is significant.

## 6. Odds ratios
`OR = exp(coefficient)` (R: `exp(coef(model))`).
- OR = 1: no effect. OR > 1: odds go up. OR < 1: odds go down.
- Trash-ball: distance OR 0.42 (odds fall as distance rises); wide orientation OR about 1.6; good hand OR about 1.589.
- The intercept's OR is not generally interpreted.

## 7. Infection example (`infection.csv`)
age 0.0095 (p=0.107); weight -0.2379 (p=0.0002). OR for weight 0.79 (95% CI 0.69 to 0.89): the odds of infection fall by about 21% per unit of weight.
(The slide writes "0.00095 x age", which looks like a typo for 0.0095.)
[GENERAL] An OR's CI is read against **1**, not 0. Weight's CI excludes 1, so it is significant; age's CI touches 1, so it is not.

## 8. Practical considerations
- Use `step()` to refine the variable list (interactions and transformations allowed).
- Diagnostics differ from linear models; the main thing to look for is outliers.
- With enough data, keep a test set to check predictions.

## 9. Choosing a model

| Dependent variable | Explanatory variables | Approach |
|---|---|---|
| Numerical | all numerical | linear / multiple regression |
| Numerical | all categorical | ANOVA (a linear model) |
| Numerical | a mix | ANCOVA (a linear model) |
| Binary | any | logistic regression |

Hypothesis testing and exploration come before this. [GENERAL] Two categorical variables with no model needed: chi-squared or Fisher's exact test.

## 10. What the exam might ask
- "Which analysis?": identify the **type of the response first**. A grade on a 0 to 100 scale is continuous, so linear regression, not logistic (practice paper Q6 traps).
- Interpret a coefficient as log-odds and an OR as a multiplier of the odds.
- Say if a variable is significant from its p-value and what its OR means.
- Why linear fails for binary: it can predict outside 0 and 1.
- Name the link (logit) and family (binomial).

## 11. Common mistakes
1. Saying "probability goes up by 0.42" (the OR multiplies the odds).
2. Reading a negative coefficient as an increase.
3. Interpreting the intercept's OR.
4. Forgetting the reference level.
5. Mixing up z (glm) and t (lm).
6. Choosing logistic just because values lie between 0 and 100.

## 12. Practice questions from the lecture form (drafted, not an official key)
Data: gender, age, weight, white-blood-cell count (WBC), infection (binary).
1. WBC difference between genders: two-sample t-test (equivalently `lm(wbc ~ gender)` with equal variances); check Normality, Wilcoxon if it fails; report CI and effect size.
2. Model for WBC: multiple linear regression `lm(wbc ~ gender + age + weight + infection)`, simplify with `step()`, check VIF and residuals, try log(wbc) if variance is not constant.
3. Model for infection: logistic regression `glm(infection ~ gender + age + weight + wbc, family = binomial)`, refine with `step()`, report ORs.
Caveat: WBC and infection may influence each other, so interpret as associations.
