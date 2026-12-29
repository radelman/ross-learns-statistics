"""https://www.youtube.com/watch?v=OWYGlwy0lkI&list=PLMrJAkhIeNNR3sNYvfgiKgcStwuPSts9V&index=21"""

import matplotlib.pyplot as plt
import numpy as np
import scipy as sp

def main() -> None:
    simulate_poisson_point_process(0.1, 100.0)
    simulate_poisson_point_process(0.5, 100.0)
    simulate_poisson_point_process(0.5, 20.0)
    simulate_poisson_point_process(1.0, 100.0)
    simulate_poisson_point_process(1.0, 10.0)

    plt.show(block=True)

def simulate_poisson_point_process(rate: float, t: float) -> None:
    num_samples = 1000
    num_events = int(100 * rate * t)

    inter_event_times = sp.stats.expon.rvs(scale=(1.0 / rate), size=(num_samples, num_events))
    event_times = np.cumsum(inter_event_times, axis=1)

    num_events_in_interval = np.sum((event_times <= t), axis=1)

    k = np.arange(num_events + 1)
    f = sp.stats.poisson.pmf(k, mu=(rate * t))

    fig = plt.figure()
    ax = fig.gca()
    ax.hist(num_events_in_interval, bins=np.linspace(-0.5, num_events + 0.5, num_events + 2), density=True, label=f"Histogram of {num_samples} Samples")
    ax.plot(k, f, label="Analytical")
    ax.set_xlim(0, k[np.argmax(np.cumsum(f) > 0.9999)])
    ax.set_title(f"Poission Point Process ($\lambda$ = {rate}, t = {t})")
    ax.set_xlabel("k")
    ax.set_ylabel("P(K = k)")
    ax.legend(loc="upper right")

if __name__ == "__main__":
    main()
