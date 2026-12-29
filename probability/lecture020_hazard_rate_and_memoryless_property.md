# Lecture 19: Hazard Rate and Memoryless Property

For the previous lecture, I showed that we can go from the exponential distribution to the the geometric distribution:

$$P\left(\left(k - 1\right)\Delta{}t < T \le k\Delta{}t\right) =
\left(1 - p\right)^{k - 1}p$$

where

$$p = 1 - e^{-\lambda\Delta{}t}$$

In this lecture, Steve discusses the hazard rate, which arises when $\lambda\Delta{}t \rightarrow 0$:

$$p = 1 - \left(1 + \left(-\lambda\Delta{}t\right) + \frac{1}{2}\left(-\lambda\Delta{}t\right)^2 + \ldots\right)$$

For small enough $\lambda\Delta{}t$,

$$p \approx \lambda\Delta{}t$$

This is only valid when $\lambda\Delta{}t \ll 1$, or when

$$\Delta{}t \ll \frac{1}{\lambda}$$
