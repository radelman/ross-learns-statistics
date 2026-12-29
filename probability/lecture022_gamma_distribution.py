"""https://www.youtube.com/watch?v=9IIcHAJlcWc&list=PLMrJAkhIeNNR3sNYvfgiKgcStwuPSts9V&index=22"""

import matplotlib.pyplot as plt
import numpy as np
import scipy as sp

def main() -> None:
    """the gamma distribution is determined by two parameters.  in this lecture, steve uses shape and rate.  it's also
    possible to use shape and scale, where scale is the inverse of rate.  we'll use shape and rate like steve does

    note that what steve actually presents in this lecture is the erlang distribution, which is where shape has been
    discretized.  the gamma distribution is the continuous version

    as the sum of independent and identically distributed random variables, the gamma distribution should approach the
    normal distribution as shape increases
    """

    simulate_poisson_point_process(0.1, 1)
    simulate_poisson_point_process(0.1, 5)
    simulate_poisson_point_process(0.1, 10)
    simulate_poisson_point_process(0.1, 50)
    simulate_poisson_point_process(0.1, 100)

    plt.show(block=True)

def simulate_poisson_point_process(rate: float, r: int) -> None:
    num_samples = 1000

    inter_event_times = sp.stats.expon.rvs(scale=(1.0 / rate), size=(num_samples, r))
    event_times = np.sum(inter_event_times, axis=1)

    t_max = 3.0 * (r / rate)

    bins = np.linspace(0.0, t_max, 100)

    t = np.linspace(0.0, t_max, 1000)
    f = sp.stats.gamma.pdf(t, r, scale=(1.0 / rate))

    g = sp.stats.norm.pdf(t, loc=(r / rate), scale=np.sqrt(r / (rate ** 2)))

    fig = plt.figure()
    ax = fig.gca()
    ax.hist(event_times, bins=bins, density=True, label=f"Histogram of {num_samples} Samples")
    ax.plot(t, f, label="Gamma Distribution")
    ax.plot(t, g, label="Normal Approximation")
    ax.set_title(f"Poission Point Process ($\lambda$ = {rate}, r = {r})")
    ax.set_xlabel("t")
    ax.set_ylabel("P(T = t)")
    ax.legend(loc="upper right")

if __name__ == "__main__":
    main()
