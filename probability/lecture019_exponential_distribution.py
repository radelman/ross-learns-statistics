"""https://www.youtube.com/watch?v=C7V3d2yB58U&list=PLMrJAkhIeNNR3sNYvfgiKgcStwuPSts9V&index=19"""

import matplotlib.pyplot as plt
import numpy as np
import scipy as sp

def main() -> None:
    compare_geometric_and_exponential_distributions(0.1, 100.0, 1.0)
    compare_geometric_and_exponential_distributions(0.1, 100.0, 2.0)
    compare_geometric_and_exponential_distributions(0.1, 100.0, 5.0)
    compare_geometric_and_exponential_distributions(0.1, 100.0, 10.0)

    plt.show(block=True)

def compare_geometric_and_exponential_distributions(rate: float, t_max: float, dt: float) -> None:
    p = 1.0 - np.exp(-rate * dt)
    k = np.arange(1, t_max / dt + 1)
    f_geom = ((1.0 - p) ** (k - 1)) * p
    F_geom = np.cumsum(f_geom)

    t = np.linspace(0.0, t_max, int(100 * dt))
    f_exp = sp.stats.expon.pdf(t, scale=(1.0 / rate))
    F_exp = sp.stats.expon.cdf(t, scale=(1.0 / rate))

    fig = plt.figure()
    ax = fig.gca()
    ax.stairs(f_geom / dt, np.concat(([0.0], k * dt)), baseline=None, label=f"Geometric Distribution ($\Delta{{}}t$ = {dt}, p = {p:2f})")
    ax.plot(t, f_exp, label=f"Exponential Distribution ($\lambda$ = {rate})")
    ax.set_title("Comparison of PDFs")
    ax.set_xlabel("t")
    ax.set_ylabel("P(T = t)")
    ax.legend(loc="upper right")

    fig = plt.figure()
    ax = fig.gca()
    ax.stairs(F_geom, np.concat(([0.0], k * dt)), baseline=None, label=f"Geometric Distribution ($\Delta{{}}t$ = {dt}, p = {p:2f})")
    ax.plot(t, F_exp, label=f"Exponential Distribution ($\lambda$ = {rate})")
    ax.set_title("Comparison of CDFs")
    ax.set_xlabel("t")
    ax.set_ylabel("P(T <= t)")
    ax.legend(loc="lower right")

if __name__ == "__main__":
    main()
