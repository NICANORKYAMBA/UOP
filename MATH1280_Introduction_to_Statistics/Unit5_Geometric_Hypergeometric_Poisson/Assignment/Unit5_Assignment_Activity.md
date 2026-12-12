# Geometric and Hypergeometric Models for an Emergency Room

**Course:** MATH 1280 Introduction to Statistics
**Student:** Nicanor Maswili
**Due:** December 16, 2026

This paper models triage and flu testing in an emergency room, following the notation of Illowsky et al. (2023) and checking each answer a second way. Sources were chosen for relevance and authority: the peer-reviewed course textbook, the assigned probability tables, and a tutorial video.

## Part 1: Geometric Distribution for Triage

### Setting up the model

Let X be the number of the triage attempt on which the first success occurs. A geometric model fits because each attempt either succeeds or fails, the attempts are independent, the probability of success stays the same on every attempt, and we stop counting at the first success (Illowsky et al., 2023, Section 4.4; Ace Tutors, 2021).

- p = probability of success on one attempt = 0.7
- q = probability of failure on one attempt = 1 − p = 0.3
- Notation: X ~ G(0.7)

### Formula

P(X = x) = q^(x − 1) · p, for x = 1, 2, 3, ...

The exponent x − 1 counts the failures that come before the first success.

### Calculation

Failure, failure, then success means x = 3:

- Step 1: P(X = 3) = (0.3)^(3 − 1) × 0.7
- Step 2: P(X = 3) = (0.3)² × 0.7
- Step 3: P(X = 3) = 0.09 × 0.7
- Step 4: P(X = 3) = **0.063**

**Check with the binomial table:** the first two attempts must both fail. With failures counted as Y ~ B(2, 0.3), the Labate (n.d.) table gives P(Y ≤ 1) = 0.91, so P(Y = 2) = 0.09, and 0.09 × 0.7 = 0.063.

**Figure 1**

*Geometric Distribution of the First Successful Triage, X ~ G(0.7)*

[FIGURE figures/fig1_geometric.png]

### Interpretation

There is a **6.3%** chance that triage first succeeds on the third attempt. The mean is μ = 1/p = 1/0.7 ≈ 1.43 attempts, and 97.3% of patients are triaged within three attempts (1 − 0.3³ = 0.973). Frequent third attempts would signal a triage problem.

## Part 2: Hypergeometric Distribution for Flu Testing

### Setting up the model

Let X be the number of flu patients among the 4 patients selected for testing. Sampling is without replacement from a fixed group of 20, so each pick changes the next one's chances and the trials are dependent. This makes it hypergeometric (Illowsky et al., 2023, Section 4.5).

- r = patients with flu (group of interest) = 5
- b = patients without flu = 20 − 5 = 15
- n = sample size = 4
- x = flu patients wanted in the sample = 2
- Notation: X ~ H(5, 15, 4)

### Formula

P(X = x) = [C(r, x) · C(b, n − x)] / C(r + b, n), where C(a, k) = a! / [k!(a − k)!]

### Calculation

- Step 1, ways to choose 2 of the 5 flu patients: C(5, 2) = 5! / (2! × 3!) = (5 × 4) / 2 = 10
- Step 2, ways to choose the other 2 from the 15 without flu: C(15, 2) = 15! / (2! × 13!) = (15 × 14) / 2 = 105
- Step 3, ways to choose any 4 of the 20 patients: C(20, 4) = 20! / (4! × 16!) = (20 × 19 × 18 × 17) / 24 = 116,280 / 24 = 4,845
- Step 4: P(X = 2) = (10 × 105) / 4,845 = 1,050 / 4,845 = **0.2167**

**Check:** the assigned hypergeometric tables (Stanford University Libraries, 2025) stop at N = 17, so I verified the answer by computing the full distribution, whose probabilities sum to 1 (Table 1).

**Table 1**

*Hypergeometric Distribution, X ~ H(5, 15, 4)*

| x | C(5, x) · C(15, 4 − x) | P(X = x) |
|---|---|---|
| 0 | 1 × 1,365 = 1,365 | 0.2817 |
| 1 | 5 × 455 = 2,275 | 0.4696 |
| 2 | 10 × 105 = 1,050 | 0.2167 |
| 3 | 10 × 15 = 150 | 0.0310 |
| 4 | 5 × 1 = 5 | 0.0010 |
| Total | 4,845 | 1.0000 |

**Figure 2**

*Hypergeometric Distribution of Flu Patients in the Sample*

[FIGURE figures/fig2_hypergeometric.png]

### Interpretation

There is about a **21.7%** chance that exactly 2 of the 4 tested patients have flu. The expected number is n · r / (r + b) = 4 × 5/20 = 1 patient. Using the binomial model by mistake, with p = 5/20 = 0.25, would give C(4, 2)(0.25)²(0.75)² = 0.2109. The gap shows why small samples taken without replacement need the hypergeometric model.

## References

Ace Tutors. (2021, February 17). *Geometric distribution EXPLAINED with examples* [Video]. YouTube. https://www.youtube.com/watch?v=3hzaPz7fO-o

Illowsky, B., Dean, S., Birmajer, D., Blount, B., Boyd, S., Einsohn, M., Helmreich, J., Kenyon, L., Lee, S., & Taub, J. (2023). *Introductory statistics* (2nd ed.). OpenStax. https://openstax.org/details/books/introductory-statistics-2e

Labate, D. (n.d.). *Tables of the binomial cumulative distribution* [PDF]. Department of Mathematics, University of Houston. https://www.math.uh.edu/~dlabate/binom_cdf.pdf

Stanford University Libraries. (2025, August 11). *Tables of the hypergeometric probability distribution* (pp. 33–50). Stanford Digital Repository. https://purl.stanford.edu/yr644sq2943
