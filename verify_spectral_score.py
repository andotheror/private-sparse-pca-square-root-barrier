"""Run numerical sanity checks for the congruence-scaled expander construction."""

from __future__ import annotations

import argparse
import json

import networkx as nx
import numpy as np
from scipy.linalg import eigh


def expander_laplacian(dimension: int, degree: int, seed: int) -> tuple[np.ndarray, float, int]:
    for offset in range(200):
        graph = nx.random_regular_graph(degree, dimension, seed=seed + offset)
        adjacency = nx.to_numpy_array(graph, dtype=float)
        laplacian = np.eye(dimension) - adjacency / degree
        eigenvalues = np.linalg.eigvalsh(laplacian)
        if eigenvalues[1] >= 0.08:
            return laplacian, float(eigenvalues[1]), seed + offset
    raise RuntimeError("Could not find a constant-gap regular graph")


def one_regime(dimension: int, degree: int, kappa: float, seed: int, draws: int) -> dict[str, float | int]:
    rng = np.random.default_rng(seed)
    base_laplacian, base_gap, graph_seed = expander_laplacian(dimension, degree, seed)
    encoded = dimension // 2
    theta = rng.uniform(-1.0, 1.0, size=encoded)
    weights = np.ones(dimension)
    weights[:encoded] += kappa * theta
    inverse_weights = np.diag(1.0 / weights)
    weighted_laplacian = inverse_weights @ base_laplacian @ inverse_weights
    tau = 1.0 / 8.0
    covariance = np.eye(dimension) - tau * weighted_laplacian
    eigenvalues, eigenvectors = eigh(covariance)
    leading = weights / np.linalg.norm(weights)
    estimated_leading = eigenvectors[:, -1]
    alignment = abs(float(estimated_leading @ leading))
    covariance_gap = float(eigenvalues[-1] - eigenvalues[-2])
    kernel_error = float(np.linalg.norm(weighted_laplacian @ weights))
    row_sparsity = int(np.max(np.count_nonzero(np.abs(covariance) > 1e-12, axis=1)))

    direction = rng.standard_normal(encoded)
    direction /= np.linalg.norm(direction)
    derivative_inverse = np.zeros((dimension, dimension))
    derivative_inverse[np.arange(encoded), np.arange(encoded)] = -kappa * direction / weights[:encoded] ** 2
    derivative_laplacian = derivative_inverse @ base_laplacian @ inverse_weights + inverse_weights @ base_laplacian @ derivative_inverse
    derivative_covariance = -tau * derivative_laplacian
    step = 1e-6
    plus_weights = weights.copy()
    minus_weights = weights.copy()
    plus_weights[:encoded] += step * kappa * direction
    minus_weights[:encoded] -= step * kappa * direction
    plus_inverse = np.diag(1.0 / plus_weights)
    minus_inverse = np.diag(1.0 / minus_weights)
    finite_difference = (-tau * (plus_inverse @ base_laplacian @ plus_inverse - minus_inverse @ base_laplacian @ minus_inverse)) / (2.0 * step)
    derivative_relative_error = float(np.linalg.norm(finite_difference - derivative_covariance, "fro") / np.linalg.norm(derivative_covariance, "fro"))

    inverse_square_root = (eigenvectors * (1.0 / np.sqrt(eigenvalues))) @ eigenvectors.T
    score_matrix = inverse_square_root @ derivative_covariance @ inverse_square_root
    fisher_theory = 0.5 * float(np.linalg.norm(score_matrix, "fro") ** 2)
    gaussian = rng.standard_normal((draws, dimension))
    directional_scores = 0.5 * (np.einsum("bi,ij,bj->b", gaussian, score_matrix, gaussian) - np.trace(score_matrix))
    fisher_empirical = float(np.mean(directional_scores**2))

    coordinate = int(rng.integers(encoded))
    coordinate_derivative_inverse = np.zeros((dimension, dimension))
    coordinate_derivative_inverse[coordinate, coordinate] = -kappa / weights[coordinate] ** 2
    coordinate_derivative = -tau * (
        coordinate_derivative_inverse @ base_laplacian @ inverse_weights
        + inverse_weights @ base_laplacian @ coordinate_derivative_inverse
    )
    coordinate_score_matrix = inverse_square_root @ coordinate_derivative @ inverse_square_root
    coordinate_rank = int(np.linalg.matrix_rank(coordinate_derivative, tol=1e-10))
    coordinate_scores = 0.5 * (
        np.einsum("bi,ij,bj->b", gaussian, coordinate_score_matrix, gaussian)
        - np.trace(coordinate_score_matrix)
    )
    moment_ratio_max = 0.0
    for moment in (2, 4, 8):
        lp = float(np.mean(np.abs(coordinate_scores) ** moment) ** (1.0 / moment))
        moment_ratio_max = max(moment_ratio_max, lp / (kappa * moment))

    decoder_ratio_max = 0.0
    for projector_loss in (1e-4, 5e-4, 2e-3, 1e-2):
        perturbation = rng.standard_normal(dimension)
        perturbation -= leading * float(leading @ perturbation)
        perturbation /= np.linalg.norm(perturbation)
        candidate = np.sqrt(1.0 - projector_loss) * leading + np.sqrt(projector_loss) * perturbation
        if np.sum(candidate[encoded:]) < 0.0:
            candidate = -candidate
        denominator = float(np.mean(candidate[encoded:]))
        if denominator < 1.0 / (2.0 * np.sqrt(dimension)):
            decoded = np.zeros(encoded)
        else:
            decoded = np.clip((candidate[:encoded] / denominator - 1.0) / kappa, -1.0, 1.0)
        squared_error = float(np.linalg.norm(decoded - theta) ** 2)
        scale = dimension * projector_loss / (kappa**2)
        decoder_ratio_max = max(decoder_ratio_max, squared_error / scale)

    record = {
        "dimension": dimension,
        "degree": degree,
        "graph_seed": graph_seed,
        "base_gap": base_gap,
        "weighted_covariance_gap": covariance_gap,
        "minimum_covariance_eigenvalue": float(eigenvalues[0]),
        "maximum_covariance_eigenvalue": float(eigenvalues[-1]),
        "row_sparsity": row_sparsity,
        "kernel_error": kernel_error,
        "leading_alignment": alignment,
        "derivative_relative_error": derivative_relative_error,
        "coordinate_derivative_rank": coordinate_rank,
        "directional_fisher_theory": fisher_theory,
        "directional_fisher_empirical": fisher_empirical,
        "fisher_relative_error": abs(fisher_empirical - fisher_theory) / fisher_theory,
        "coordinate_moment_ratio_max": moment_ratio_max,
        "decoder_ratio_max": decoder_ratio_max,
    }
    assert base_gap >= 0.08
    assert row_sparsity == degree + 1
    assert eigenvalues[0] >= 0.5
    assert abs(eigenvalues[-1] - 1.0) <= 1e-10
    assert covariance_gap > 0.005
    assert kernel_error <= 1e-10
    assert alignment >= 1.0 - 1e-10
    assert derivative_relative_error <= 1e-6
    assert coordinate_rank <= 2
    assert record["fisher_relative_error"] <= 0.08
    assert moment_ratio_max <= 2.0
    assert decoder_ratio_max <= 5.0
    return record


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--draws", type=int, default=12000)
    args = parser.parse_args()
    regimes = [(48, 4, 0.20, 202700), (96, 4, 0.12, 202701), (160, 4, 0.07, 202702)]
    records = [one_regime(*regime, draws=args.draws) for regime in regimes]
    print(json.dumps(records, indent=2))


if __name__ == "__main__":
    main()
