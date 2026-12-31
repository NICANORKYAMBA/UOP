# Using the Central Limit Theorem to Study Tourism Revenue in Pushkar

**Course:** MATH 1280 Introduction to Statistics
**Student:** Nicanor Maswili
**Due:** January 6, 2027

Let X be the daily tourism revenue of Pushkar in million INR, with population mean μ = 3.7 and population standard deviation σ = 0.52. The sample contains n = 30 random days from several years. Revenue swings with festivals and seasons, so the shape of X is unknown and probably skewed, yet the Central Limit Theorem (CLT) still lets us find probabilities.

I chose sources for relevance, currency, authority, audience and bias. The course textbook (Illowsky et al., 2023) is current, peer reviewed and written for students, and it supplies every formula. Penn State's STAT 414 lesson adds sample size guidance from a university department, and the University of Arizona (n.d.) table is the course's standard normal table.

## Part 1: The Central Limit Theorem and Related Ideas

The CLT states that if we repeatedly draw samples of size n and compute their means, those means tend to follow a normal distribution, more closely as n grows (Illowsky et al., 2023, Section 7.1). This holds "regardless of the distribution of the underlying random sample," and for a skewed population a sample of "at least 25 or 30" usually gives an adequate approximation (Penn State Eberly College of Science, n.d.). With n = 30, Pushkar's sample means are therefore approximately normal.

**Sampling distribution of the sample mean.** The means of all possible 30-day samples form the sampling distribution of X̄:

X̄ ~ N(μ, σ/√n), so μ_{X̄} = 3.7 and σ_{X̄} = 0.52/√30 = 0.52/5.4772 = 0.0949

The quantity σ/√n is the standard error of the mean (Illowsky et al., 2023, Section 7.1). It is far smaller than 0.52 because good and bad days cancel out in an average.

**CLT for sums.** The total of the same 30 days, ΣX, is also approximately normal, with ΣX ~ N(nμ, √n·σ) (Illowsky et al., 2023, Section 7.2). It answers questions about totals.

**Law of Large Numbers.** As samples get larger, the sample mean "tends to get closer and closer to μ" (Illowsky et al., 2023, Section 7.3). The CLT illustrates this, because σ/√n shrinks as n grows. For Pushkar's planners, 30 days give a useful estimate of mean revenue, and 120 days would halve the standard error. One caution applies: the CLT describes means and sums, not single days, so the chance that one day earns under 3.5 million INR needs the distribution of X itself (Illowsky et al., 2023, Section 7.3).

## Part 2a: Probability that the Sample Mean Is Between 3.5 and 3.8

**Step 1: Standard error.** σ_{X̄} = σ/√n = 0.52/√30 = 0.0949

**Step 2: z-scores.** Using z = (x̄ − μ)/(σ/√n):

z₁ = (3.5 − 3.7)/0.0949 = −0.2/0.0949 = −2.11

z₂ = (3.8 − 3.7)/0.0949 = 0.1/0.0949 = 1.05

**Step 3: Table values.** From the standard normal table (University of Arizona, n.d.), P(Z < 1.05) = 0.85314 and P(Z < −2.11) = 0.01743.

**Step 4: Probability.**

P(3.5 < X̄ < 3.8) = P(−2.11 < Z < 1.05) = 0.85314 − 0.01743 = 0.83571

About 83.6% of random 30-day samples will have a mean between 3.5 and 3.8 million INR (0.8363 with unrounded z-scores).

[FIGURE figures/fig1_clt_mean_sum.png]

*Figure 1.* Sampling distributions of the 30-day mean (a) and total (b), with the Part 2 probabilities shaded.

## Part 2b: Probability that the 30-Day Total Is Less than 110 Million INR

**Step 1: Mean of the sum.** μ_{ΣX} = nμ = 30 × 3.7 = 111 million INR

**Step 2: Standard deviation of the sum.** σ_{ΣX} = √n·σ = √30 × 0.52 = 5.4772 × 0.52 = 2.848 million INR

**Step 3: z-score.** Using z = (Σx − nμ)/(√n·σ):

z = (110 − 111)/2.848 = −1/2.848 = −0.35

**Step 4: Probability.** From the table, P(ΣX < 110) = P(Z < −0.35) = 0.36317

There is about a 36.3% chance (0.3628 unrounded) that 30 random days total less than the month's 110 million INR. The month sits only a third of a standard deviation below the expected 111 million, so it is not unusual. Planners should focus on totals more than two standard deviations from 111 million, below about 105.3 or above about 116.7 million INR.

## Conclusion

The CLT turns uneven daily revenue into a predictable normal model for averages and totals. A 30-day mean will very likely fall between 3.5 and 3.8 million INR, and a 30-day total below 110 million INR happens about one time in three, giving the city a benchmark for judging weak months.

## References

Illowsky, B., Dean, S., Birmajer, D., Blount, B., Boyd, S., Einsohn, M., Helmreich, J., Kenyon, L., Lee, S., & Taub, J. (2023). *Introductory statistics 2e*. OpenStax. https://openstax.org/details/books/introductory-statistics-2e

Penn State Eberly College of Science. (n.d.). Lesson 27: The central limit theorem. In *STAT 414: Introduction to probability theory*. The Pennsylvania State University. https://online.stat.psu.edu/stat414/Lesson27

University of Arizona. (n.d.). *Standard normal distribution: Table values represent the area to the left of the Z score* [Table]. https://math.arizona.edu/~rsims/ma464/standardnormaltable.pdf
