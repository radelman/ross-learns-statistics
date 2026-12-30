"""https://www.youtube.com/watch?v=h9j849vAsAA&list=PLMrJAkhIeNNR3sNYvfgiKgcStwuPSts9V&index=25"""

import matplotlib.pyplot as plt
import numpy as np
import scipy as sp

import matplotlib.pyplot as plt
import numpy as np
import scipy as sp

def main() -> None:
    """in this lecture, steve derives the chi-squared distribution for one degree of freedom.  higher degrees of
    freedom would require slightly more involved math, but we can leave that to scipy.  in the meantime, we implement
    and plot the chi-squared distribution for one degree of freedom here
    """

    num_samples = 1000

    x = sp.stats.norm.rvs(size=num_samples)

    y = x ** 2

    bins = np.linspace(-5.0, 5.0, 50)
    z = np.linspace(-5.0, 5.0, 1000)

    fig = plt.figure()
    ax = fig.gca()
    ax.hist(x, bins=bins, density=True, label=f"X, Histogram of {num_samples} Samples")
    ax.plot(z, sp.stats.norm.pdf(z), label="X, Analytical")
    ax.set_title("X ~ N(0, 1)")
    ax.set_xlabel("x")
    ax.set_ylabel("P(X = x)")
    ax.legend(loc="upper right")

    fig = plt.figure()
    ax = fig.gca()
    ax.hist(y, bins=bins, density=True, label=f"Y, Histogram of {num_samples} Samples")
    ax.plot(z, (1.0 / np.sqrt(z)) * sp.stats.norm.pdf(np.sqrt(z)), label="Y, Analytical")
    ax.set_ylim(top=2.0)
    ax.set_title("Y = X^2")
    ax.set_xlabel("y")
    ax.set_ylabel("P(Y = y)")
    ax.legend(loc="upper right")

    plt.show(block=True)

if __name__ == "__main__":
    main()
