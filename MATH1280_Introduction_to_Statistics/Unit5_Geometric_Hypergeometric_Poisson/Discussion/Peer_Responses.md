# MATH 1280 Unit 5: Peer Responses

Author: Nicanor Maswili
Course: MATH 1280 Introduction to Statistics

Post at least **2** replies by Wednesday, December 16 (minimum 75 words, three to four sentences or more). All numbers in these replies were checked by calculation. Three drafts are provided; pick any two.

---

## Peer Response 1: to Betha Owuor

Hi Betha,

I liked how you explained that 10.42% describes the long run over many similar hours, not a promise that six orders will come once in every ten hours. I got the same 0.1042 with the same steps. For planning bread and staff, though, the bakery may care more about busy hours in general than about exactly six orders. The cumulative form in the course text handles that: P(X ≥ 6) = 1 − P(X ≤ 5) = 1 − 0.7851 = 0.2149, so about one weekday hour in five brings six or more orders (Illowsky et al., 2023, Section 4.6). Would you size the morning bake around that 21% figure, or around the average of 4?

References

Illowsky, B., Dean, S., Birmajer, D., Blount, B., Boyd, S., Einsohn, M., Helmreich, J., Kenyon, L., Lee, S., & Taub, J. (2023). *Introductory statistics* (2nd ed.). OpenStax. https://openstax.org/books/introductory-statistics-2e/pages/4-6-poisson-distribution

---

## Peer Response 2: to Danny Morales

Hi Danny,

Your Excel check with =POISSON.DIST(6,4,FALSE) is a handy way to confirm the 10.42% without working out the factorials by hand. Your last point, that this figure covers exactly six and not six or more, can be answered with the same function. When the last argument is TRUE, Excel returns the cumulative probability from 0 up to x (Microsoft, n.d.), so =1-POISSON.DIST(5,4,TRUE) gives P(X ≥ 6) = 1 − 0.7851 = 0.2149. I also agree that repeated attempts at the limited-edition bread are not separate orders. Counting attempts until the first success is really the geometric model from Section 4.4 (Illowsky et al., 2023). Do you think the bakery should log failed attempts separately so they do not inflate λ?

References

Illowsky, B., Dean, S., Birmajer, D., Blount, B., Boyd, S., Einsohn, M., Helmreich, J., Kenyon, L., Lee, S., & Taub, J. (2023). *Introductory statistics* (2nd ed.). OpenStax. https://openstax.org/details/books/introductory-statistics-2e

Microsoft. (n.d.). *POISSON.DIST function*. Microsoft Support. https://support.microsoft.com/en-us/office/poisson-dist-function-8fe148ff-39a2-46cb-abf3-7772695d9636

---

## Peer Response 3: to Mohona Sorkar

Hi Mohona,

Your mean and variance check is a practical way to test whether the Poisson model holds, and the NIST handbook you cited supports it in two ways. First, it notes that when λ is a whole number, both λ and λ − 1 are modes, so 3 and 4 orders are the most likely counts, each at about 0.1954 (NIST/SEMATECH, n.d.). Six orders, at 0.1042, is about half as likely as the peak, which fits your point that it is a fairly ordinary busy hour. Second, the handbook gives the sample mean as the estimator of λ, so the bakery could record a few weeks of hourly counts, use their average as λ, and then compare the variance with it as you suggest. How many weeks of data do you think would be enough before trusting that estimate?

References

NIST/SEMATECH. (n.d.). *1.3.6.6.19. Poisson distribution*. In *NIST/SEMATECH e-handbook of statistical methods*. National Institute of Standards and Technology. https://www.itl.nist.gov/div898/handbook/eda/section3/eda366j.htm
