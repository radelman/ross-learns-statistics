# Lecture 19: Exponential Distribution

## From Geometric to Exponential

The exponential distribution is often called the continuous version of the geometric distribution.
To see why, start with the geometric distribution:

$$P\left(K = k\right) = \left(1 - p\right)^{k - 1}p$$

Set $t = k\Delta{t}$ so that the $k$-th Bernoulli trial corresponds to the time between $\left(k - 1\right)\Delta{}t$ and $k\Delta{}t$.
Then:

$$P\left(K = k\right) =
P\left(K = \frac{t}{\Delta{}t}\right) =
P\left(\left(k - 1\right)\Delta{}t < T \le k\Delta{}t\right) =
P\left(t - \Delta{}t < T \le t\right) =
\left(1 - p\right)^{\frac{t}{\Delta{}t} - 1}p$$

Even if we halve $\Delta{t}$, we still want $E\left[T\right]$ to remain the same, so

$$E\left[T\right] =
E\left[K\right]\Delta{}t =
\frac{\Delta{}t}{p} =
\frac{1}{\lambda}$$

for some constant $\lambda$.
Rearranging, we get

$$p = \lambda\Delta{}t$$

and

$$P\left(t - \Delta{}t < T \le t\right) =
\left(1 - \lambda\Delta{}t\right)^{\frac{t}{\Delta{}t} - 1}\lambda\Delta{}t$$

This is the total probability over this interval.
The average marginal probability is

$$f\left(t\right) =
\frac{P\left(t - \Delta{}t < T \le t\right)}{\Delta{t}} =
\left(1 - \lambda\Delta{}t\right)^{\frac{t}{\Delta{}t} - 1}\lambda$$

Taking $\Delta{}t \rightarrow 0$ and rearranging, we get

$$f\left(t\right) = \lambda{}e^{-\lambda{}t}$$

which is exactly the exponential distribution!

## From Exponential to Geometric

We can go the other way.
Start with the exponential distribution:

$$f_\text{exp}\left(t\right) = \lambda{}e^{-\lambda{}t}$$

We can discretize this distribution by partitioning the domain into $\Delta{}t$-wide intervals and integrating over each one:

$$P\left(\left(k - 1\right)\Delta{}t < T \le k\Delta{}t\right) =
\int_{\left(k - 1\right)\Delta{}t}^{k\Delta{}t}f_\text{exp}\left(t\right)dt$$

$$P\left(\left(k - 1\right)\Delta{}t < T \le k\Delta{}t\right) =
\int_{\left(k - 1\right)\Delta{}t}^{k\Delta{}t}\lambda{}e^{-\lambda{}t}dt$$

$$P\left(\left(k - 1\right)\Delta{}t < T \le k\Delta{}t\right) =
\left[-e^{-\lambda{}t}\right]_{t = \left(k - 1\right)\Delta{}t}^{k\Delta{}t}$$

$$P\left(\left(k - 1\right)\Delta{}t < T \le k\Delta{}t\right) =
e^{-\lambda\left(k - 1\right)\Delta{}t} - e^{-\lambda{}k\Delta{}t}$$

$$P\left(\left(k - 1\right)\Delta{}t < T \le k\Delta{}t\right) =
e^{-\lambda\left(k - 1\right)\Delta{}t}\left(1 - e^{-\lambda\Delta{}t}\right)$$

$$P\left(\left(k - 1\right)\Delta{}t < T \le k\Delta{}t\right) =
\left(e^{-\lambda\Delta{}t}\right)^{k - 1}\left(1 - e^{-\lambda\Delta{}t}\right)$$

$$P\left(\left(k - 1\right)\Delta{}t < T \le k\Delta{}t\right) =
\left(1 - p\right)^{k - 1}p$$

where

$$p = 1 - e^{-\lambda\Delta{}t}$$

This expression is the geometric distribution!
Thus, the probability of a success happening during the $k$-th interval is exactly equal to the probability of a success happening on the $k$-th Bernoulli trial with this per-trial probability.
