"""Comparer deux estimateurs de la VaR pour des pertes simulées normales."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm


def main():
    level = 0.95
    model = norm(loc=33, scale=10)
    rng = np.random.default_rng(42)
    samples = model.rvs(size=(1000, 1000), random_state=rng)

    true_var = model.ppf(level)
    true_cte = model.expect(lb=true_var, conditional=True)
    empirical_var = np.quantile(samples, level, axis=1, method="inverted_cdf")
    normal_var = samples.mean(axis=1) + norm.ppf(level) * samples.std(axis=1, ddof=1)
    tail_losses = samples > empirical_var[:, None]
    empirical_cte = np.sum(samples, axis=1, where=tail_losses) / tail_losses.sum(axis=1)

    estimates = [
        ("VaR empirique", empirical_var, true_var),
        ("VaR paramétrique", normal_var, true_var),
        ("CTE empirique", empirical_cte, true_cte),
    ]
    for label, values, truth in estimates:
        rmse = np.sqrt(np.mean((values - truth) ** 2))
        print(f"{label} | Référence {truth:.2f} | Moyenne {values.mean():.2f} | RMSE {rmse:.2f}")

    fig, ax = plt.subplots(figsize=(8, 4))
    bins = np.histogram_bin_edges(np.concatenate([empirical_var, normal_var]), bins=30)
    ax.hist(empirical_var, bins=bins, alpha=0.55, label="VaR empirique")
    ax.hist(normal_var, bins=bins, alpha=0.55, label="VaR paramétrique")
    ax.axvline(true_var, color="black", linestyle="--", label="VaR théorique")
    ax.set(title="Estimation de la VaR à 95 % — loi normale",
           xlabel="VaR estimée", ylabel="Nombre de simulations")
    ax.legend()
    fig.savefig("simulation.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
