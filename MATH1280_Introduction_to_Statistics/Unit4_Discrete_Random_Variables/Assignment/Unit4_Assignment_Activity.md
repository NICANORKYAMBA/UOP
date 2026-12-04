# Probability Tools for FreshMart Groceries

**Course:** MATH 1280 Introduction to Statistics
**Student:** Nicanor Maswili
**Due:** December 9, 2026

This paper applies discrete probability tools to three FreshMart decisions.

## Question 1: Validating the Snack Distribution

Let X be the snack type a customer buys. A discrete probability distribution function (PDF) is valid only if it meets two conditions (Illowsky et al., 2023, Section 4.1; Grant, 2022a):

1. Each probability is between 0 and 1: 0 ≤ P(x) ≤ 1.
2. The probabilities add up to 1: ΣP(x) = 1.

**Table 1**

*Snack Purchase Distribution*

| Snack, x | P(x) | Between 0 and 1? |
|---|---|---|
| Chips | 0.35 | Yes |
| Cookies | 0.30 | Yes |
| Nuts | 0.20 | Yes |
| Crackers | 0.15 | Yes |
| Total | 1.00 | |

Condition 1 holds for every snack, and ΣP(x) = 0.35 + 0.30 + 0.20 + 0.15 = **1.00**, so condition 2 holds. This is a **valid** discrete probability distribution.

If the probabilities did not sum to 1, the distribution would be invalid:

- **A sum below 1** means outcomes are missing, such as a snack the table leaves out.
- **A sum above 1** means outcomes are double-counted or the data contain errors.

Either way, expected values from the table would be wrong and inventory plans would rest on false numbers, so the data must be corrected first, for example by adding an "Other" category.

## Question 2: Expected Value and Standard Deviation per Juice Sale

Let X be the price of one juice purchase. The expected value is μ = E(X) = Σ x·P(x), and the standard deviation is σ = √(Σ (x − μ)²·P(x)) (Illowsky et al., 2023, Section 4.2; Grant, 2022b).

**Table 2**

*Expected Value and Variance Calculations*

| Size | x ($) | P(x) | x·P(x) | (x − μ)² | (x − μ)²·P(x) |
|---|---|---|---|---|---|
| Small | 3.50 | 0.40 | 1.40 | (3.50 − 4.90)² = 1.96 | 0.7840 |
| Medium | 5.00 | 0.35 | 1.75 | (5.00 − 4.90)² = 0.01 | 0.0035 |
| Large | 7.00 | 0.25 | 1.75 | (7.00 − 4.90)² = 4.41 | 1.1025 |
| Total | | 1.00 | **4.90** | | **1.8900** |

**Step 1, expected value:** μ = 1.40 + 1.75 + 1.75 = **$4.90**

**Step 2, variance:** σ² = 0.7840 + 0.0035 + 1.1025 = **1.89**

**Step 3, standard deviation:** σ = √1.89 = **$1.37** (1.3748)

**Check:** using the shortcut formula, E(X²) = 12.25(0.40) + 25(0.35) + 49(0.25) = 25.90, and σ² = 25.90 − 4.90² = 1.89, which matches.

On average, FreshMart earns **$4.90 per juice sale**. Individual sales usually fall within about $1.37 of that figure. Over 1,000 sales, the store can expect revenue of about $4,900.

## Question 3: Binomial Distribution for Bread Quality

Each loaf either meets the standard (success) or does not (failure). The loaves are tested independently, and p = 0.90 is the same for every loaf. So X ~ B(n, 0.90), with

P(X = x) = C(n, x) · pˣ · qⁿ⁻ˣ, where q = 1 − p = 0.10 (Illowsky et al., 2023, Section 4.3).

The Labate (n.d.) table lists cumulative probabilities only up to p = 0.5. I therefore also used Y = n − X, the number of loaves that fail, which follows B(n, 0.10), to confirm each answer from the table.

### a. Exactly 10 of 12 loaves meet the standard

Here n = 12 and x = 10.

- C(12, 10) = 12! / (10! × 2!) = 66
- (0.90)¹⁰ = 0.3486784
- (0.10)² = 0.01

P(X = 10) = 66 × 0.3486784 × 0.01 = **0.2301**

**Table check:** X = 10 means Y = 2 failures, so P(Y = 2) = P(Y ≤ 2) − P(Y ≤ 1) = 0.8891 − 0.6590 = **0.2301**.

There is about a **23.0%** chance that exactly 10 of the 12 loaves pass.

### b. At least 8 of 10 loaves meet the standard

Here n = 10. "At least 8" means X = 8, 9, or 10:

- P(X = 8) = C(10, 8)(0.90)⁸(0.10)² = 45 × 0.4304672 × 0.01 = 0.1937
- P(X = 9) = C(10, 9)(0.90)⁹(0.10)¹ = 10 × 0.3874205 × 0.10 = 0.3874
- P(X = 10) = C(10, 10)(0.90)¹⁰(0.10)⁰ = 1 × 0.3486784 × 1 = 0.3487

P(X ≥ 8) = 0.1937 + 0.3874 + 0.3487 = **0.9298**

**Table check:** X ≥ 8 means Y ≤ 2 failures, so P(Y ≤ 2) = **0.9298** from the n = 10, p = 0.10 row (Labate, n.d.).

**Figure 1**

*Binomial Distribution of Passing Loaves (n = 10, p = 0.90)*

[FIGURE figures/fig1_binomial_n10.png]

There is a **93.0%** chance that at least 8 of 10 loaves pass. If tests often show fewer than 8 passing loaves, the 90% success rate is probably overstated, and FreshMart should review its baking process.

## References

Grant, C. M. (2022a, January 23). *4.1 Probability distribution function PDF for a discrete random variable* [Video]. YouTube. https://www.youtube.com/watch?v=V4mPXlKCems

Grant, C. M. (2022b, January 24). *4.2 Mean or expected value and standard deviation* [Video]. YouTube. https://www.youtube.com/watch?v=s3J0Hey4DzA

Illowsky, B., Dean, S., Birmajer, D., Blount, B., Boyd, S., Einsohn, M., Helmreich, J., Kenyon, L., Lee, S., & Taub, J. (2023). *Introductory statistics* (2nd ed.). OpenStax. https://openstax.org/books/introductory-statistics-2e/pages/4-introduction

Labate, D. (n.d.). *Tables of the binomial cumulative distribution* [PDF]. Department of Mathematics, University of Houston. https://www.math.uh.edu/~dlabate/binom_cdf.pdf
