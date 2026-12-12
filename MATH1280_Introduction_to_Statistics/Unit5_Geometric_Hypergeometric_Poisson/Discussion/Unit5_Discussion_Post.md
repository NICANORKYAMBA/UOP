# Poisson Model for Weekday Bread Orders

**Course:** MATH 1280 Introduction to Statistics
**Student:** Nicanor Maswili
**Due:** December 16, 2026

## Defining the Variable and Notation

Let X be the number of online bread orders the bakery receives in one hour on a weekday. The bakery gets 4 orders per hour on average, so the mean of the distribution is μ = λ = 4. In the notation of the course text, this is written X ~ P(4), which reads "X follows a Poisson distribution with mean 4" (Illowsky et al., 2023, Section 4.6).

## Formula

The Poisson probability formula is:

P(X = x) = (e^(−λ) × λ^x) / x!

where:

- x = the number of orders we want (here, 6)
- λ = the average number of orders per hour (here, 4)
- e = Euler's number, about 2.71828
- x! = x factorial, the product 1 × 2 × ... × x

## Calculation Steps

Substituting x = 6 and λ = 4: P(X = 6) = (e^(−4) × 4^6) / 6!

Step 1: e^(−4) = 0.0183156

Step 2: 4^6 = 4 × 4 × 4 × 4 × 4 × 4 = 4,096

Step 3: 6! = 1 × 2 × 3 × 4 × 5 × 6 = 720

Step 4: multiply the first two results: 0.0183156 × 4,096 = 75.0209

Step 5: divide by 6!: 75.0209 / 720 = 0.1042

**P(X = 6) ≈ 0.1042**

I checked the answer with cumulative probabilities: P(X ≤ 6) − P(X ≤ 5) = 0.8893 − 0.7851 = 0.1042, which matches. In a calculator such as the TI-83, this is poissonpdf(4, 6), as shown in the course text (Illowsky et al., 2023, Section 4.6).

## Interpretation

There is roughly a 10.4% chance that the bakery gets exactly 6 orders in a given weekday hour. The most likely counts are 3 and 4, at about 19.5% each, so 6 orders is a busier hour than usual but not rare. This is useful for staffing: an hour with 6 or more orders happens about 21% of the time (1 − 0.7851), so the bakery should plan for those peaks rather than only for the average.

## Why the Poisson Distribution Fits

Several features of the situation match the conditions for a Poisson model (Illowsky et al., 2023, Section 4.6; Zedstatistics, 2017):

1. **Counting events in a fixed interval.** We count orders within one hour, a fixed stretch of time. This differs from the geometric (trials until a success) and the binomial (successes in n trials).
2. **A known average rate.** The mean of 4 per hour is known, and λ is the only parameter needed.
3. **Independence and a steady rate.** One order does not make the next more or less likely, the time since the last order does not matter, and the weekday rate is the same in every hour.
4. **No fixed upper limit.** In theory, the count can be any non-negative whole number, unlike the binomial, where X can never exceed n.
5. **Spread set by the mean.** The standard deviation is σ = √μ = √4 = 2 orders, so the variance equals the mean (4).

One caution from my own work in cloud operations: we often model incoming requests per minute as Poisson, but the model breaks down when events cluster, for example during a flash sale. If the bakery runs a promotion, orders may arrive in bursts and stop being independent, so the rate should be re-estimated for those hours.

**Question for the class:** If weekend orders were twice as frequent, how would you change λ, and would you still trust the Poisson model?

## References

Illowsky, B., Dean, S., Birmajer, D., Blount, B., Boyd, S., Einsohn, M., Helmreich, J., Kenyon, L., Lee, S., & Taub, J. (2023). *Introductory statistics* (2nd ed.). OpenStax. https://openstax.org/books/introductory-statistics-2e/pages/4-6-poisson-distribution

Zedstatistics. (2017, April 18). *Poisson distribution explained in under 15 minutes!* [Video]. YouTube. https://www.youtube.com/watch?v=cPOChr_kuQs
