"""Deterministic checks of the matrix entropy bounds and their continuum example."""

from itertools import combinations

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.optimize import minimize


ATOL = 3e-10
IDENTITY = np.eye(2)
OFF_DIAGONAL = np.array([[0.0, 1.0], [1.0, 0.0]])
D = np.array([[1.0, 1.0], [1.0, -1.0]])
STIFFNESS = (35 / 16) * IDENTITY + D
BETA = np.log1p(1 / np.arange(1.0, 4.0))


def positive_sqrt(matrix):
    eigenvalues, eigenvectors = np.linalg.eigh(matrix)
    assert np.min(eigenvalues) >= -ATOL
    return (eigenvectors * np.sqrt(np.maximum(eigenvalues, 0))) @ eigenvectors.T


def occupations(omega, beta):
    exponent = -omega * beta
    return np.exp(exponent) / -np.expm1(exponent)


def minimum_temperature_slope(beta, n):
    return min((beta[i] - beta[j]) / (n[j] - n[i])
               for i, j in combinations(range(len(n)), 2))


def check_decomposition(weights, n, occupation):
    identity = np.eye(occupation.shape[0])
    assert_allclose(weights.sum(axis=0), identity, atol=ATOL)
    assert_allclose(np.tensordot(n, weights, axes=1), occupation, atol=ATOL)
    assert np.min(np.linalg.eigvalsh(weights)) >= -ATOL


def upper_weights(n, occupation):
    identity = np.eye(occupation.shape[0])
    hot = (occupation - n[0] * identity) / (n[-1] - n[0])
    weights = np.zeros((n.size, *occupation.shape))
    weights[0] = identity - hot
    weights[-1] = hot
    return weights


def transmission(weights, response):
    count = len(weights)
    transformed = [response @ weight @ response.conj().T for weight in weights]
    matrix = np.empty((count, count))
    for i, first in enumerate(weights):
        for j, second in enumerate(transformed):
            matrix[i, j] = 4 * np.trace(first @ second).real
    assert_allclose(matrix, matrix.T, atol=ATOL)
    assert np.min(matrix) >= -ATOL
    return matrix


def pair_entropy(omega, beta, n, weights, response):
    amplitudes = transmission(weights, response)
    return omega * sum(
        amplitudes[i, j] * (beta[i] - beta[j]) * (n[j] - n[i])
        for i, j in combinations(range(len(n)), 2)
    )


def entropy_costs(beta, n, occupation, response):
    identity = np.eye(occupation.shape[0])
    return np.array([
        inverse_temperature * (response @ (occupation - population * identity)
                               @ response.conj().T).real
        for inverse_temperature, population in zip(beta, n)
    ])


def affine_entropy(omega, weights, costs):
    return 4 * omega * sum(np.trace(weight @ cost) for weight, cost in zip(weights, costs))


def compare_tomography(total, occupation, response):
    total_root = positive_sqrt(total)
    noise_moment = total_root @ occupation @ total_root
    position_noise = response @ (total + 2 * noise_moment) @ response.conj().T
    inverse_response = np.linalg.inv(response)
    recovered_total = -inverse_response.imag
    recovered_moment = (inverse_response @ position_noise @ inverse_response.conj().T
                        - recovered_total) / 2
    assert_allclose(recovered_total, total, atol=ATOL)
    assert_allclose(recovered_moment, noise_moment, atol=ATOL)
    return total_root @ response @ total_root


def compare_witness(omega, beta, n, weights, occupation, response, entropy):
    roots = np.vstack([positive_sqrt(weight) for weight in weights])
    identity = np.eye(roots.shape[0])
    occupation_blocks = np.diag(np.repeat(n, occupation.shape[0]))
    projection = roots @ roots.T
    lifted_response = roots @ response @ roots.T
    leakage = (identity - projection) @ occupation_blocks @ roots
    commutator = occupation @ response - response @ occupation
    squared = np.linalg.norm(occupation_blocks @ lifted_response
                             - lifted_response @ occupation_blocks)**2
    block_sum = (np.linalg.norm(commutator)**2 + np.linalg.norm(leakage @ response)**2
                 + np.linalg.norm(response @ leakage.T)**2)
    assert_allclose(squared, block_sum, atol=ATOL)
    pair_sum = 0.25 * np.sum(transmission(weights, response) * (n[:, None] - n)**2)
    assert_allclose(squared, pair_sum, atol=ATOL)

    eigenvalues = np.clip(np.linalg.eigvalsh(occupation), n[0], n[-1])
    index = np.clip(np.searchsorted(n, eigenvalues), 1, len(n) - 1)
    variance_floor = np.sum((eigenvalues - n[index - 1]) * (n[index] - eigenvalues))
    smallest_singular_value = np.linalg.svd(response, compute_uv=False)[-1]
    lower = 2 * omega * minimum_temperature_slope(beta, n) * (
        np.linalg.norm(commutator)**2 + 2 * smallest_singular_value**2 * variance_floor
    )
    assert lower <= entropy + ATOL


def compare_rank_robust_witness(omega, beta, n, total, occupation, response, entropy):
    root = positive_sqrt(total)
    noise_moment = root @ occupation @ root
    commutator = noise_moment @ response @ total - total @ response @ noise_moment
    total_norm = np.linalg.norm(total, 2)
    lower = 2 * omega * minimum_temperature_slope(beta, n) * (
        np.linalg.norm(commutator) / total_norm
    )**2
    upper = 2 * total.shape[0] * (beta[0] - beta[-1]) * omega * n[-1]
    assert lower <= entropy + ATOL and entropy <= upper + ATOL
    return lower


def check_general_matrices():
    rng = np.random.default_rng(92361)
    for _ in range(18):
        dimension = 3
        omega = rng.uniform(0.4, 2.0)
        beta = np.array([1.8, 1.2, 0.7, 0.3])
        n = occupations(omega, beta)
        factors = rng.standard_normal((len(beta), dimension, dimension))
        positive = factors @ factors.swapaxes(-1, -2)
        inverse_root = np.linalg.inv(positive_sqrt(positive.sum(axis=0)))
        weights = inverse_root @ positive @ inverse_root
        occupation = np.tensordot(n, weights, axes=1)
        check_decomposition(weights, n, occupation)

        factor = rng.standard_normal((dimension, dimension))
        total = 0.3 * np.eye(dimension) + factor @ factor.T
        real_part = rng.standard_normal((dimension, dimension))
        response = np.linalg.inv(real_part + real_part.T - 1j * total)
        compressed = compare_tomography(total, occupation, response)
        assert_allclose(compressed.imag, compressed @ compressed.conj().T, atol=ATOL)
        costs = entropy_costs(beta, n, occupation, compressed)
        entropy = pair_entropy(omega, beta, n, weights, compressed)
        assert_allclose(entropy, affine_entropy(omega, weights, costs), atol=ATOL)
        chosen_upper = upper_weights(n, occupation)
        check_decomposition(chosen_upper, n, occupation)
        assert entropy <= affine_entropy(omega, chosen_upper, costs) + ATOL
        compare_witness(omega, beta, n, weights, occupation, compressed, entropy)
        compare_rank_robust_witness(omega, beta, n, total, occupation, response, entropy)


def check_indistinguishability_and_positive_cases():
    n = occupations(1.0, BETA)
    response = np.array([[1j]])
    equilibrium = np.array([[[0.0]], [[1.0]], [[0.0]]])
    occupation = np.array([[n[1]]])
    conducting = upper_weights(n, occupation)
    check_decomposition(equilibrium, n, occupation)
    check_decomposition(conducting, n, occupation)
    assert_allclose(pair_entropy(1.0, BETA, n, equilibrium, response), 0, atol=ATOL)
    assert pair_entropy(1.0, BETA, n, conducting, response) > 0

    # The occupations already lie at permitted bath temperatures. Mixing
    # between their eigenspaces is sufficient to make the entropy positive.
    spectral = np.array([np.diag([1.0, 0.0]), np.zeros((2, 2)), np.diag([0.0, 1.0])])
    occupation = np.diag(n[[0, -1]])
    check_decomposition(spectral, n, occupation)
    assert_allclose(pair_entropy(1.0, BETA, n, spectral, 1j * IDENTITY), 0, atol=ATOL)
    response = np.linalg.inv(D - 1j * IDENTITY)
    entropy = pair_entropy(1.0, BETA, n, spectral, response)
    assert entropy > 0
    compare_witness(1.0, BETA, n, spectral, occupation, response, entropy)

    # The same positive certificate works with one zero damping eigenvalue.
    total = np.diag([1.0, 0.5, 0.0])
    dispersive = np.array([[3.0, 1.0, 0.1], [1.0, 2.0, 0.3], [0.1, 0.3, 2.0]])
    response = np.linalg.inv(dispersive - 1j * total)
    weights = np.array([np.diag([1.0, 0.0, 0.0]), np.diag([0.0, 0.0, 1.0]),
                        np.diag([0.0, 1.0, 0.0])])
    occupation = np.tensordot(n, weights, axes=1)
    compressed = compare_tomography(total, occupation, response)
    entropy = pair_entropy(1.0, BETA, n, weights, compressed)
    assert compare_rank_robust_witness(1.0, BETA, n, total, occupation, response, entropy) > 0


def middle_decomposition(n, middle):
    cold = np.diag([0.5, 0.0])
    hot = np.diag([0.0, 0.5])
    fraction = (n[1] - n[0]) / (n[2] - n[0])
    displacement = 0.5 * IDENTITY - middle
    return np.array([cold + (1 - fraction) * displacement, middle,
                     hot + fraction * displacement])


def check_two_mode_optimum():
    omega = 1.0
    n = occupations(omega, BETA)
    occupation = np.diag([(n[0] + n[1]) / 2, (n[1] + n[2]) / 2])
    response = np.linalg.inv(D - 1j * IDENTITY)
    costs = entropy_costs(BETA, n, occupation, response)
    q = (costs[0] + costs[2]) / 2 - costs[1]

    qtrace = np.trace(q)
    quotient = np.sqrt(qtrace**2 - 4 * q[0, 1]**2)
    diagonal = 1 - qtrace / (2 * quotient)
    off_diagonal = q[0, 1] / quotient
    analytic = diagonal * IDENTITY + off_diagonal * OFF_DIAGONAL
    assert 3 / 8 < diagonal < 0.5

    def objective(parameters):
        x, y, z = parameters
        return -(q[0, 0] * x + q[1, 1] * y + 2 * q[0, 1] * z)

    def determinants(parameters):
        x, y, z = parameters
        return np.array([x * y, (1.5 - x) * (0.5 - y), (0.5 - x) * (1.5 - y)]) - z**2

    numerical = minimize(
        objective, [0.24, 0.26, -0.01], method="SLSQP",
        bounds=[(0, 0.5), (0, 0.5), (-0.5, 0.5)],
        constraints={"type": "ineq", "fun": determinants}, options={"ftol": 1e-14},
    )
    assert numerical.success, numerical.message
    assert_allclose(numerical.x, [diagonal, diagonal, off_diagonal], atol=2e-6)
    assert_allclose(numerical.fun, -np.trace(q @ analytic), atol=ATOL)
    optimal = middle_decomposition(n, analytic)
    commuting = middle_decomposition(n, 0.5 * IDENTITY)
    check_decomposition(optimal, n, occupation)
    check_decomposition(commuting, n, occupation)
    optimum = pair_entropy(omega, BETA, n, optimal, response)
    commuting_minimum = pair_entropy(omega, BETA, n, commuting, response)
    assert_allclose(commuting_minimum - optimum, 2 * (qtrace - quotient), atol=ATOL)
    assert commuting_minimum - optimum > 0.0026
    print(f"Two-mode minimum at ω=1: {optimum:.10f}; commuting minimum: {commuting_minimum:.10f}")


def spectrum(omega):
    return 25 * omega / (4 + omega**2)**2


def damping(s):
    return 25 * (s + 4) / (16 * (s + 2)**2)


def continuum_response(omega):
    return np.linalg.inv(STIFFNESS - (3 * omega**2 + 1j * omega * damping(-1j * omega))
                         * IDENTITY)


def perturbation(omega):
    position = (omega - 1) / 0.02
    if abs(position) >= 1:
        return 0.0
    return -0.01 * np.exp(1 - 1 / (1 - position**2))


def continuum_entropy(omega, case):
    n = occupations(omega, BETA)
    if n[-1] < 1e-250:
        return 0.0  # The remaining tail is below floating-point quadrature precision.
    occupation = np.diag([(n[0] + n[1]) / 2, (n[1] + n[2]) / 2])
    if case == "upper":
        weights = upper_weights(n, occupation)
    else:
        epsilon = perturbation(omega) if case == "noncommuting" else 0.0
        middle = (0.5 - 2 * epsilon**2) * IDENTITY + epsilon * OFF_DIAGONAL
        weights = middle_decomposition(n, middle)
    check_decomposition(weights, n, occupation)
    response = spectrum(omega) * continuum_response(omega)
    return pair_entropy(omega, BETA, n, weights, response) / (2 * np.pi)


def check_continuum():
    for stiffness in np.linalg.eigvalsh(STIFFNESS):
        assert stiffness > 0
        polynomial = np.polymul([3, 0, stiffness], [1, 4, 4])
        polynomial += [0, 0, 25 / 16, 25 / 4, 0]
        assert np.max(np.roots(polynomial).real) < 0

    for s in (0.25, 1.2, 3.0):
        integral, _ = quad(lambda omega: 2 * spectrum(omega) / (np.pi * omega)
                           * s / (s**2 + omega**2), 0, np.inf)
        assert_allclose(integral, damping(s), atol=ATOL)
    assert_allclose(continuum_response(1), np.linalg.inv(D - 1j * IDENTITY), atol=ATOL)
    for omega in (0.1, 0.99, 1.0, 1.01, 3.0):
        n = occupations(omega, BETA)
        occupation = np.diag([(n[0] + n[1]) / 2, (n[1] + n[2]) / 2])
        response = continuum_response(omega)
        assert_allclose(omega * damping(-1j * omega).real, spectrum(omega), atol=ATOL)
        compare_tomography(spectrum(omega) * IDENTITY, occupation, response)

    def integrate(case):
        intervals = [(0, 0.98), (0.98, 1.02), (1.02, np.inf)]
        return sum(quad(continuum_entropy, left, right, args=(case,), epsabs=1e-11)[0]
                   for left, right in intervals)

    commuting = integrate("commuting")
    noncommuting = integrate("noncommuting")
    maximum = integrate("upper")
    assert_allclose(commuting, 0.0462974344, atol=2e-9, rtol=0)
    assert_allclose(maximum, 0.1153610203, atol=2e-9, rtol=0)
    assert_allclose(commuting - noncommuting, 2.5598721e-6, atol=2e-10, rtol=0)
    print(f"Continuum minimum gap is at least {commuting - noncommuting:.9g}.")
    print(f"Best commuting rate: {commuting:.10f}; maximum rate: {maximum:.10f}")


def check_finite_calibration():
    beta = BETA[:2]
    omega = 1.0
    n = occupations(omega, beta)
    total = np.diag([1.0, 0.0])
    moment = np.mean(n) * total
    response = np.linalg.inv(IDENTITY - 1j * total)
    noise = response @ (total + 2 * moment) @ response.conj().T
    exact = 0.5 * np.log(4 / 3)

    def norm(matrix):
        return np.linalg.norm(matrix, 2)

    for error in (0.0, 0.0001):
        given_response = response + error * OFF_DIAGONAL
        given_noise = noise + error * IDENTITY
        inverse = np.linalg.inv(given_response)
        inverse_norm = norm(inverse)
        radius = inverse_norm * error
        assert radius < 1
        inverse_bound = inverse_norm / (1 - radius)
        total_error = inverse_norm**2 * error / (1 - radius)
        given_total = -inverse.imag
        given_moment = (inverse @ given_noise @ inverse.conj().T - given_total).real / 2
        moment_error = 0.5 * (
            inverse_bound**2 * error
            + total_error * norm(given_noise) * (inverse_bound + inverse_norm)
            + total_error
        )
        assert norm(total - given_total) <= total_error + ATOL
        assert norm(moment - given_moment) <= moment_error + ATOL

        costs = 4 * omega * np.array([
            b * (given_response @ (given_moment - population * given_total)
                 @ given_response.conj().T).real
            for b, population in zip(beta, n)
        ])
        slope = (costs[1] - costs[0]) / (n[1] - n[0])
        intercept = costs[0] - n[0] * slope
        center = np.trace(intercept @ given_total + slope @ given_moment)
        dual_error = (total_error * np.linalg.norm(intercept, "nuc")
                      + moment_error * np.linalg.norm(slope, "nuc"))
        total_bound = norm(given_total) + total_error
        frozen_error = 4 * total.shape[0] * beta[0] * total_bound * omega * (
            error * (2 * norm(given_response) + error) * total_bound * (n[1] - n[0])
            + norm(given_response)**2 * (moment_error + n[1] * total_error)
        )
        assert abs(exact - center) <= dual_error + frozen_error + ATOL
        assert center - dual_error - frozen_error > 0


def main():
    check_general_matrices()
    check_indistinguishability_and_positive_cases()
    check_two_mode_optimum()
    check_continuum()
    check_finite_calibration()
    print("All entropy-production checks passed.")


if __name__ == "__main__":
    main()
