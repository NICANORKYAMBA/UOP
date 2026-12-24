# Using the Normal Distribution to Guide Support for Rural Households

**Course:** MATH 1280 Introduction to Statistics
**Student:** Nicanor Maswili
**Due:** December 30, 2026

Household income X in the community follows a normal distribution with mean μ = $3,000 and standard deviation σ = $500, written X ~ N(3000, 500). For each question I compute a z-score, read the standard normal table, and check the answer with the Empirical Rule.

I chose sources by relevance, currency, authority, audience, and bias. The course textbook (Illowsky et al., 2023) is peer reviewed, current, written for students, and defines the formulas used here. The University of Arizona (n.d.) table is the one assigned by the course, and its five-decimal values come from a university mathematics department with no commercial interest. The NIST/SEMATECH (n.d.) handbook, a neutral government reference, confirms the definition of the standard normal distribution.

## Method

A z-score tells how many standard deviations a value lies above or below the mean (Illowsky et al., 2023, Section 6.1):

z = (x − μ) / σ

Standardizing turns any normal variable into the standard normal distribution, which has μ = 0 and σ = 1 (NIST/SEMATECH, n.d.). The table then gives P(Z < z), the area to the left of z (University of Arizona, n.d.). The table's rows give z to one decimal place, and its columns give the second decimal.

## Question 1: Probability of Income Below $2,500

**Step 1: Compute the z-score.**

z = (2500 − 3000) / 500 = −500 / 500 = **−1.00**

An income of $2,500 is exactly one standard deviation below the mean.

**Step 2: Read the table.** In the row for −1.0 and the column for .00, the table gives 0.15866 (University of Arizona, n.d.).

**Step 3: State the probability.** Because the table already gives the area to the left, no subtraction is needed:

P(X < 2500) = P(Z < −1.00) = **0.15866**, or about **15.9%**.

**Check.** The Empirical Rule says about 68% of values lie within one standard deviation of the mean (Illowsky et al., 2023, Section 6.1). By symmetry the other 32% splits equally between the tails, so about 16% lies below $2,500, matching 0.15866.

## Question 2: Z-Score and Percentile Rank of Income of $3,500

**Step 1: Compute the z-score.**

z = (3500 − 3000) / 500 = 500 / 500 = **1.00**

**Step 2: Read the table.** In the row for 1.0 and the column for .00, the table gives 0.84134 (University of Arizona, n.d.).

**Step 3: Convert to a percentile.** The kth percentile is the value with k% of the data below it (Illowsky et al., 2023, Section 6.2). Since P(X < 3500) = 0.84134, about 84.1% of families earn less than $3,500, so this family is at about the **84th percentile**. Only 1 − 0.84134 = 0.15866, or 15.9%, of families earn more.

**Check.** By symmetry, the area below z = 1 equals the area above z = −1, so 0.84134 should equal 1 − 0.15866. It does, which confirms both table readings.

## Interpretation of the Results

**Figure 1**

*Areas Under the Income Distribution for the Two Questions*

[FIGURE figures/fig1_income_areas.png]

*Note.* The dashed line marks the mean of $3,000. The tick labels show each income with its z-score.

Figure 1 shows that the two answers are mirror images. Panel (a) shades the 15.9% of area below $2,500, and panel (b) shades the 84.1% below $3,500. The unshaded right tail in panel (b) is the same size as the shaded tail in panel (a), so as many families earn above $3,500 as below $2,500.

These results can guide decisions on resources. If the community has, say, 400 households, about 0.15866 × 400 ≈ 63 of them earn less than $2,500 and could be the first group to receive food or school-fee support. A family earning $3,500 earns more than about five out of six households, so it would be a lower priority for need-based aid.

One caution matters, in my view. Real incomes are often skewed to the right, with a few high earners, while the normal model assumes a perfectly symmetric curve. Before acting on these figures, I would draw a histogram of the collected incomes to confirm that the data are close to symmetric. If they are skewed, the true share of families below $2,500 may differ from 15.9%.

## References

Illowsky, B., Dean, S., Birmajer, D., Blount, B., Boyd, S., Einsohn, M., Helmreich, J., Kenyon, L., Lee, S., & Taub, J. (2023). *Introductory statistics 2e*. OpenStax. https://openstax.org/details/books/introductory-statistics-2e

NIST/SEMATECH. (n.d.). *Normal distribution*. In *e-Handbook of statistical methods* (Section 1.3.6.6.1). National Institute of Standards and Technology. https://www.itl.nist.gov/div898/handbook/eda/section3/eda3661.htm

University of Arizona. (n.d.). *Standard normal distribution: Table values represent the area to the left of the Z score* [Table]. https://math.arizona.edu/~rsims/ma464/standardnormaltable.pdf
