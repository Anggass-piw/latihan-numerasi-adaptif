"""Model IRT 1PL untuk latihan numerasi adaptif (estimasi kemampuan EAP)."""
import numpy as np


def probability(theta, b, a=1.0):
    return 1.0 / (1.0 + np.exp(-a * (theta - b)))


def fisher_information(theta, b, a=1.0):
    p = probability(theta, b, a)
    return a ** 2 * p * (1 - p)


def estimate_theta(responses, questions, grid=None):
    """responses: list (b, a, correct). EAP pada grid theta -3..3 dengan prior normal."""
    if grid is None:
        grid = np.linspace(-3, 3, 121)
    prior = np.exp(-0.5 * grid ** 2); prior /= prior.sum()
    log_post = np.log(prior + 1e-12)
    for b, a, correct in responses:
        p = np.clip(probability(grid, b, a), 1e-6, 1 - 1e-6)
        log_post += np.log(p if correct else (1 - p))
    log_post -= log_post.max()
    post = np.exp(log_post); post /= post.sum()
    return float(np.sum(grid * post)), float(np.sqrt(np.sum((grid - np.sum(grid * post)) ** 2 * post)))


if __name__ == "__main__":
    theta, se = estimate_theta([(-1.0, 1.0, True), (0.0, 1.0, False), (0.5, 1.0, True)], None)
    print("estimasi theta:", round(theta, 3), "| SE:", round(se, 3))
