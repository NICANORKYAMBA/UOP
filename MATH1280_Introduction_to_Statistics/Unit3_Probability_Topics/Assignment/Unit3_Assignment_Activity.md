# Probability Activities at Greenfield High School

**Course:** MATH 1280 Introduction to Statistics
**Student:** Nicanor Maswili
**Due:** December 2, 2026

This paper applies basic probability ideas to three Greenfield High School activities.

## Question 1: Probability Terms

Group A rolls one die and sorts results as even or odd. Group B flips a coin and then rolls a die.

**Experiment.** A planned operation done under controlled conditions whose result is not known in advance (Illowsky et al., 2023, Section 3.1). Rolling the die is Group A's experiment; flipping the coin and then rolling the die is Group B's.

**Outcome.** A single result, such as rolling a 4 (Group A) or Heads then 3, written H3 (Group B).

**Sample space.** The set of all possible outcomes (Illowsky et al., 2023, Section 3.1). For Group A, S = {1, 2, 3, 4, 5, 6}. For Group B, S = {H1, H2, H3, H4, H5, H6, T1, T2, T3, T4, T5, T6}, which has 2 × 6 = 12 outcomes.

**Event.** Any combination of outcomes, written with a capital letter (Illowsky et al., 2023, Section 3.1). In Group A, E = rolling an even number = {2, 4, 6} and O = rolling an odd number = {1, 3, 5}.

**Probability.** A number from 0 to 1 that measures how likely an event is; with equally likely outcomes, P(A) = (outcomes in A) / (outcomes in S) (Illowsky et al., 2023, Section 3.1). So P(E) = 3/6 = 0.5 for Group A, and P(H3) = 1/12 ≈ 0.083 for Group B.

**Mutually exclusive events.** Events that cannot happen at the same time, so P(A AND B) = 0 (Illowsky et al., 2023, Section 3.2). Even and odd in Group A are mutually exclusive: E and O share no outcome, so P(E AND O) = 0, and by the addition rule P(E OR O) = 0.5 + 0.5 = 1 (Blitz-Jones, 2020).

**Independent events.** Events where one happening does not change the probability of the other, so P(A AND B) = P(A)P(B) (Illowsky et al., 2023, Section 3.2). In Group B, the coin cannot influence the die. Checking with H = Heads and E = even: P(H AND E) = 3/12 = 0.25, and P(H)P(E) = 0.5 × 0.5 = 0.25, so the events are independent (Ace Tutors, 2021).

## Question 2: Workshop Participation

From the table, 50 students took both workshops, 70 − 50 = 20 took Leadership only, 80 − 50 = 30 took Team Building only, and 50 took neither, a total of 150.

### a. Venn diagram

**Figure 1**

*Venn Diagram of Workshop Participation (n = 150)*

[FIGURE figures/fig1_venn.png]

The overlap shows that L and T are **not mutually exclusive**, since P(L AND T) = 50/150 ≈ 0.333. The addition rule gives P(L OR T) = 70/150 + 80/150 − 50/150 = 100/150 ≈ 0.667, which matches the 20 + 50 + 30 = 100 students inside the circles (Illowsky et al., 2023, Section 3.3; The Organic Chemistry Tutor, 2019).

### b. Tree diagram

The first branches show Leadership; the second show Team Building given that result, so they are conditional, for example P(T | L) = 50/70 (Illowsky et al., 2023, Section 3.5).

**Figure 2**

*Tree Diagram of Workshop Participation*

[FIGURE figures/fig2_tree.png]

Multiplying along each path gives the joint probabilities at the end of each branch, for example (70/150)(50/70) = 50/150, and the four paths sum to 1 (Blitz-Jones, 2019).

The tree also tests independence. P(T | L) = 50/70 ≈ 0.714, but P(T) = 80/150 ≈ 0.533. Since these differ, taking Leadership makes Team Building more likely, so **L and T are dependent** (Illowsky et al., 2023, Section 3.4).

## Question 3: Drawing Balls

The box has 8 green and 4 yellow balls, 12 in total.

### a. CASE 1: With replacement

The green ball is returned, so the draws are independent:

P(G then Y) = (8/12) × (4/12) = 32/144 = **2/9 ≈ 0.2222**

### b. CASE 2: Without replacement

Removing a green ball leaves 4 yellow among 11 balls, so the second draw depends on the first:

P(G then Y) = (8/12) × (4/11) = 32/132 = **8/33 ≈ 0.2424**

CASE 2 is higher because removing a green ball raises the yellow share from 4/12 to 4/11. The multiplication rule is P(A AND B) = P(A)P(B) for independent draws and P(A)P(B | A) for dependent ones (Illowsky et al., 2023, Section 3.3; Blitz-Jones, 2019).

## Conclusion

Even and odd results are mutually exclusive, coin and die results are independent, and the two workshops are overlapping, dependent events. Drawing with replacement gives 2/9; without replacement, 8/33.

## References

Ace Tutors. (2021, February 4). *Mutually exclusive vs. independent events explained in 4 minutes* [Video]. YouTube. https://www.youtube.com/watch?v=aVqmWW3xmdU

Blitz-Jones, J. (2019, April 8). *The multiplication rule of probability: Explained* [Video]. YouTube. https://www.youtube.com/watch?v=BQrQBnsKUOU

Blitz-Jones, J. (2020, October 5). *Addition rule of probability: Explained* [Video]. YouTube. https://www.youtube.com/watch?v=g-ARnzajpu4

Illowsky, B., Dean, S., Birmajer, D., Blount, B., Boyd, S., Einsohn, M., Helmreich, J., Kenyon, L., Lee, S., & Taub, J. (2023). *Introductory statistics* (2nd ed.). OpenStax. https://openstax.org/books/introductory-statistics-2e/pages/3-introduction

The Organic Chemistry Tutor. (2019, March 26). *Conditional probability with Venn diagrams & contingency tables* [Video]. YouTube. https://www.youtube.com/watch?v=sqDVrXq_eh0
