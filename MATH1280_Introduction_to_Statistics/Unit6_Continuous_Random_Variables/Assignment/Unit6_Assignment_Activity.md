# Modeling Airport Check-In and Security Times with Continuous Distributions

**Course:** MATH 1280 Introduction to Statistics
**Student:** Nicanor Maswili
**Due:** December 23, 2026

I model the airport data with two continuous distributions and check each answer twice. I chose sources by relevance, currency, authority, audience, and bias. The peer-reviewed course textbook (Illowsky et al., 2023) is current, written for students, and sets the course notation. The NIST/SEMATECH (n.d.-a, n.d.-b) handbook, a government reference for engineers with no commercial interest, cross-checks the formulas. The assigned video (The Organic Chemistry Tutor, 2019) is less authoritative, so it only confirmed setup steps.

## Question 1: Continuous Probability Density Functions

A continuous random variable can take any value in an interval. Check-in time is one: a passenger could take 7, 7.4, or 7.41 minutes. Its probability density function f(x) is a curve with f(x) ≥ 0 where the area between two values is the probability that X lands between them, and the total area is 1 (Illowsky et al., 2023, Section 5.1).

A discrete distribution differs in three ways:

- **Counting versus measuring.** Y = passengers checked in per hour can only be 0, 1, 2, and so on. X = check-in time is measured.
- **Single values.** P(Y = 40) can be positive. P(X = 7) = 0, because a point has no width and so no area (Illowsky et al., 2023, Section 5.1). Only intervals carry probability, so P(7 < X < 10) = P(7 ≤ X ≤ 10).
- **Reaching a total of 1.** Discrete probabilities are added. For X, the area under f(x) from 5 to 15 is 1, and the height f(x) is a density, not a probability.

## Question 2: Uniform Distribution for On-Time Passengers

Let X = check-in time in minutes for an on-time passenger. All times from 5 to 15 minutes are equally likely, so X ~ U(5, 15), with a = 5 and b = 15.

**Formula:** f(x) = 1 / (b − a), for a ≤ x ≤ b, and P(c < X < d) = (d − c) · 1 / (b − a) (Illowsky et al., 2023, Section 5.2).

- Step 1: f(x) = 1 / (15 − 5) = 1/10 = 0.1
- Step 2: width of the interval = d − c = 10 − 7 = 3
- Step 3: P(7 < X < 10) = 3 × 0.1 = **0.30**

**Check:** P(X < x) = (x − a) / (b − a), so P(X < 10) − P(X < 7) = 5/10 − 2/10 = 0.30.

**Figure 1**

*Uniform Density of On-Time Check-In Times, X ~ U(5, 15)*

[FIGURE figures/fig1_uniform.png]

In Figure 1 the density is a rectangle 10 wide and 0.1 high, with area 1. The shaded strip covers 3 of the 10 minutes, so it holds 30% of the area.

**Interpretation:** about 30% of on-time passengers take 7 to 10 minutes, or about 60 of every 200. The mean is (a + b)/2 = 10 minutes (NIST/SEMATECH, n.d.-b), so staffing desks for 10 minutes per passenger would leave half running longer.

## Question 3: Exponential Distribution for Late Arrivals

Let X = minutes for a late passenger to clear security and reach the gate, with mean μ = 10.

**Decay parameter:** m = 1/μ = 1/10 = 0.1 per minute, so X ~ Exp(0.1).

**Formulas:** f(x) = m · e^(−mx) for x ≥ 0, and P(X < x) = 1 − e^(−mx) (Illowsky et al., 2023, Section 5.3).

- Step 1: f(x) = 0.1 · e^(−0.1x)
- Step 2: P(X < 5) = 1 − e^(−0.1 × 5)
- Step 3: P(X < 5) = 1 − e^(−0.5)
- Step 4: e^(−0.5) = 0.6065
- Step 5: P(X < 5) = 1 − 0.6065 = **0.3935**

**Check:** NIST/SEMATECH (n.d.-a) writes F(x) = 1 − e^(−x/β), where the scale β equals the mean when the curve starts at 0. With β = 10, F(5) = 1 − e^(−0.5) = 0.3935.

**Figure 2**

*Exponential Density of Security-to-Gate Times, X ~ Exp(0.1)*

[FIGURE figures/fig2_exponential.png]

In Figure 2 the curve peaks at 0 and falls, so short times are most likely, but a long tail runs past 30 minutes. The shaded area is 0.3935.

**Interpretation:** only about 39% of late passengers reach the gate within 5 minutes. Someone reaching security 5 minutes before the gate closes is more likely to miss the flight than make it, which in my view justifies a fast-track lane.

## References

Illowsky, B., Dean, S., Birmajer, D., Blount, B., Boyd, S., Einsohn, M., Helmreich, J., Kenyon, L., Lee, S., & Taub, J. (2023). *Introductory statistics 2e*. OpenStax. https://openstax.org/details/books/introductory-statistics-2e

NIST/SEMATECH. (n.d.-a). Exponential distribution. In *e-Handbook of statistical methods* (Section 1.3.6.6.7). National Institute of Standards and Technology. https://www.itl.nist.gov/div898/handbook/eda/section3/eda3667.htm

NIST/SEMATECH. (n.d.-b). Uniform distribution. In *e-Handbook of statistical methods* (Section 1.3.6.6.2). National Institute of Standards and Technology. https://www.itl.nist.gov/div898/handbook/eda/section3/eda3662.htm

The Organic Chemistry Tutor. (2019, September 11). *Continuous probability uniform distribution problems* [Video]. YouTube. https://www.youtube.com/watch?v=KfunVw-0AH0
