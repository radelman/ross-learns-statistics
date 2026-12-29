"""https://www.youtube.com/watch?v=pm4si2u-ZC4&list=PLMrJAkhIeNNR3sNYvfgiKgcStwuPSts9V&index=24"""

import matplotlib.pyplot as plt
import numpy as np
import scipy as sp

def main() -> None:
    """this code is almost identical to the previous lecture's, except instead of calculating Y's PDF using

    f_Y = (1 / a) * f_X((y - b) / a)

    which works for any linear function, we transform the parameters for X's distribution to those for Y
    """

    num_samples = 1000

    x_mu = 5.0
    x_sigma = 3.0

    x = sp.stats.norm.rvs(loc=x_mu, scale=x_sigma, size=num_samples)

    a = 2.0
    b = -7.0

    y = a * x + b

    y_mu = a * x_mu + b
    y_sigma = np.sqrt((a ** 2) * (x_sigma) ** 2)

    bins = np.linspace(-20.0, 20.0, 40)
    z = np.linspace(-20.0, 20.0, 1000)

    fig = plt.figure()
    ax = fig.gca()
    ax.hist(x, bins=bins, density=True, label=f"X, Histogram of {num_samples} Samples")
    ax.plot(z, sp.stats.norm.pdf(z, loc=x_mu, scale=x_sigma), label="X, Analytical")
    ax.set_title("X")
    ax.set_xlabel("x")
    ax.set_ylabel("P(X = x)")
    ax.legend(loc="upper right")

    fig = plt.figure()
    ax = fig.gca()
    ax.hist(y, bins=bins, density=True, label=f"Y, Histogram of {num_samples} Samples")
    ax.plot(z, sp.stats.norm.pdf(z, loc=y_mu, scale=y_sigma), label="Y, Analytical")
    ax.set_title(f"Y = {a} * X {"+" if b >= 0.0 else "-"} {np.abs(b)}")
    ax.set_xlabel("y")
    ax.set_ylabel("P(Y = y)")
    ax.legend(loc="upper right")

    plt.show(block=True)

if __name__ == "__main__":
    main()
