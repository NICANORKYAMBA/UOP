Subject: Normal Distribution of Coffee Wait Times: Properties, Z-Score, and Probability

## Key Properties and Their Practical Benefits

My coffee wait time, X, is normally distributed, with μ = 8 minutes and a standard deviation of σ = 2 minutes, so X ~ N(8, 2). Four properties of this distribution are useful here.

1. **Bell shape and symmetry.** The curve is a mirror image on either side of its center, so the mean equals the median (Illowsky et al., 2023, Chapter 6 introduction). For me, this means 8 minutes is both the average wait and the middle wait: on half of all mornings I wait less than 8 minutes, and on the other half I wait longer.
2. **Two parameters describe everything.** The distribution depends only on μ and σ (Illowsky et al., 2023, Chapter 6 introduction). With just "8 and 2," I can answer any question about my wait.
3. **The Empirical Rule.** About 68% of values fall less than one σ from μ, 95% less than two, and 99.7% less than three (Illowsky et al., 2023, Section 6.1). For my coffee, about 68% of waits fall between 6 and 10 minutes, 95% between 4 and 12, and 99.7% between 2 and 14. The practical benefit is planning: since z = 2 for 12 minutes and the table gives 0.97725 in row 2.0, allowing 12 minutes covers about 97.7% of days (University of Arizona, n.d.).
4. **Z-scores standardize any value.** A z-score tells how many standard deviations a value lies above or below the mean (Illowsky et al., 2023, Section 6.1). This makes unusual days easy to spot. A 15-minute wait has z = (15 − 8)/2 = 3.5, which is beyond the 99.7% range, so it signals a real problem such as a staff shortage rather than normal variation.

One limit is worth noting. Wait times cannot be negative, and a true normal curve extends forever in both directions. In this case the model is still reasonable, because 0 minutes is four standard deviations below the mean. The table's lowest row, z = −3.9, already shows an area of only 0.00005 (University of Arizona, n.d.), so the impossible negative region has almost no probability.

## Z-Score and Probability of Waiting More Than 10 Minutes

**Step 1: Standardize.** Using z = (x − μ)/σ (Illowsky et al., 2023, Section 6.1):

z = (10 − 8) / 2 = 2 / 2 = **1.00**

So a 10-minute wait is exactly one standard deviation above the mean.

**Step 2: Read the table.** The University of Arizona (n.d.) table lists the probability below each z value. In the row for 1.0 and the column for .00, the value is 0.84134, so P(X < 10) = P(Z < 1.00) = 0.84134.

**Step 3: Use the complement.** Because the table covers only values below z, the upper tail is P(X > x) = 1 − P(X < x) (Illowsky et al., 2023, Section 6.2):

P(X > 10) = 1 − 0.84134 = **0.15866**, or about **15.9%**.

**Check with the Empirical Rule.** About 68% of waits lie between 6 and 10 minutes, which leaves 32% outside that range. By symmetry, half of that 32%, or 16%, lies above 10 minutes, which agrees with 0.15866.

**Interpretation.** On roughly 16 mornings out of every 100, or about 5 days in a 31-day month, I should expect to wait more than 10 minutes. On a tight schedule, budgeting 10 minutes is not enough, but 12 minutes is.

References

Illowsky, B., Dean, S., Birmajer, D., Blount, B., Boyd, S., Einsohn, M., Helmreich, J., Kenyon, L., Lee, S., & Taub, J. (2023). *Introductory statistics 2e*. OpenStax. https://openstax.org/details/books/introductory-statistics-2e

University of Arizona. (n.d.). *Standard normal distribution: Table values represent the area to the left of the Z score* [Table]. https://math.arizona.edu/~rsims/ma464/standardnormaltable.pdf
