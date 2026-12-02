"""Reproduce the charged-lepton matching in SYMMETRIC-FLAVOUR-MEDIATOR.md."""

import numpy as np

from verify_flavour_mediator import DATA, ckm
from verify_symmetric_mediator import ERRORS, TWO_PASSES, canonical_example, one_split_transfer


SCALE = '1e16 GeV'
# Antusch, Hinze and Saad, arXiv:2510.01312v2, Eq. (2.4) and SM Table 2.
LEPTONS = np.array([2.6935e-6, 5.6745e-4, .009639])
LEPTON_ERRORS = np.array([.0091e-6, .0192e-4, .000033])
WEAK_LEPTONS = np.array([2.77713e-6, 5.85042e-4, .0099378])


def electron_prediction(down, muon, tau):
    return 3 * np.prod(down) / (muon * tau)


def current_bounds(bottom, muon, tau):
    lower = np.sqrt((bottom**2 - muon**2) / (tau**2 - muon**2))
    return lower, bottom / tau


def verify_split(down, leptons, projector):
    identity = np.eye(3)
    fundamental = np.diag(down) @ (identity - projector)
    exceptional = np.diag(down) @ projector
    charged = fundamental - 3 * exceptional
    np.testing.assert_allclose(projector @ projector, projector, atol=1e-12)
    assert np.linalg.matrix_rank(fundamental) == 2
    assert np.linalg.matrix_rank(exceptional) == 1
    np.testing.assert_allclose(fundamental + exceptional, np.diag(down), atol=1e-16)
    np.testing.assert_allclose(np.linalg.det(charged), -3*np.prod(down), rtol=1e-12)
    _, singular, right_h = np.linalg.svd(charged)
    np.testing.assert_allclose(singular[::-1], leptons, rtol=1e-10)
    return right_h.conj().T[:, ::-1]


def sparse_witness(down, leptons):
    d, strange, bottom = down
    r, t = (strange/bottom)**2, (d/strange)**2
    trace = (sum(leptons**2) - d**2 - 9*strange**2 - bottom**2) / (16*bottom**2)
    inverse = (sum(leptons**-2) - d**-2 - 1/(9*strange**2) - bottom**-2) * (9*d**2/16)
    # Squared family coefficients x and y satisfy rx + (1+x)y = trace
    # and x + (x+t)y = inverse. The quadratic has opposite-sign roots.
    coefficients = [1-r, 1+trace-r*t-inverse, t*trace-inverse]
    assert coefficients[0] > 0 > coefficients[2]
    x = max(np.roots(coefficients))
    y = (trace-r*x) / (1+x)
    assert x > 0 and y > 0
    eta, gamma = np.sqrt([x, y])
    projector = np.outer([0, 1, gamma], [eta, 1, 0])
    right = verify_split(down, leptons, projector)
    current = abs(right[2, 2])
    np.testing.assert_allclose(sum(leptons**2 * abs(right[2])**2), bottom**2)
    low, high = current_bounds(bottom, *leptons[1:])
    assert low <= current <= high
    print(f'  eta = {eta:.8f}, gamma = {gamma:.8f}, ||C45|| = {np.linalg.norm(projector, 2):.7f}')
    print(f'  |W_b,tau| = {current:.8f}, within [{low:.8f}, {high:.8f}]')


def least_strength_witness(down, leptons):
    """Attain the spectral-norm lower bound over unrestricted complementary splits."""
    d, strange, bottom = down
    electron, muon, tau = leptons
    q = 3*d/electron
    minimum = (q + 3/q) / 4
    w = (muon**2 + tau**2 - bottom**2 - (q*strange)**2) / ((q*q-1)*(bottom**2-strange**2))
    assert q >= 3 and 0 <= w <= 1
    base = np.outer([0, 1, 0], [np.sqrt(minimum**2-1), 1, 0])
    scale = np.eye(3) - 4*base
    eigenvalues, original_axes = np.linalg.eigh(scale @ scale.T)
    np.testing.assert_allclose(eigenvalues, [(3/q)**2, 1, q**2], rtol=2e-12)
    # Place the contraction on d and the expanding direction in the s,b plane.
    axis = np.array([0, np.sqrt(1-w), np.sqrt(w)])
    target_axes = np.column_stack(([1, 0, 0], [0, -axis[2], axis[1]], axis))
    rotation = target_axes @ original_axes.T
    projector = rotation @ base @ rotation.T
    verify_split(down, leptons, projector)
    np.testing.assert_allclose(np.linalg.norm(projector, 2), minimum, rtol=1e-12)
    print(f'  sharp minimum ||C45|| = {minimum:.7f} at q = {q:.7f}, w = {w:.8f}')


def check_quark_matching(down):
    """Keep the original up data, CKM, phases and Higgs coupling at the adjusted down point."""
    up, _, sines, cp = DATA[SCALE]
    ckm_matrix = ckm(sines, cp)
    phases = next(pair for branch, pair, _, _ in TWO_PASSES[SCALE] if branch == 'inverse')
    target_up = ckm_matrix.conj().T @ np.diag(up*np.exp(1j*np.array([0, *phases]))) @ ckm_matrix.conj()
    k0 = (np.prod(up) / np.prod(down)**2)**(1/3)
    middle = target_up / (k0*np.outer(down, down))
    transfer, _, r, _ = one_split_transfer(middle, down, k0, direct=False)
    higgs = 4.
    overlap, _ = canonical_example(target_up, down, transfer/np.sqrt(higgs), higgs)
    print(f'  canonical quarks at y* = {higgs:g}: bilinear spread {r:.5f}, squared X overlap {overlap:.5f}')


def main():
    down = np.array(DATA[SCALE][1])
    errors = np.array(ERRORS[SCALE][3:6])
    electron, muon, tau = LEPTONS
    predicted = electron_prediction(down, muon, tau)
    lower = electron_prediction(down-errors, *(LEPTONS+LEPTON_ERRORS)[1:])
    upper = electron_prediction(down+errors, *(LEPTONS-LEPTON_ERRORS)[1:])
    ratio = np.prod(LEPTONS) / np.prod(down)
    weak_ratio = np.prod(WEAK_LEPTONS) / np.prod(DATA['MZ'][1])
    print(f'  det ratio from data: GUT {ratio:.7f}, MZ {weak_ratio:.7f}')
    print(f'  electron: prediction {predicted:.9g}, data {electron:.9g}, excess {predicted/electron-1:.5%}')
    print(f'  one-error input box for the prediction [{lower:.9g}, {upper:.9g}]')
    assert lower < electron < upper
    print('Central down, muon and tau inputs')
    central = np.array([predicted, muon, tau])
    sparse_witness(down, central)
    least_strength_witness(down, central)

    # A compatibility witness. The electron enters only this later choice of
    # down inputs. The three lepton observations stay at their central values.
    left, right = 0., 1.
    assert electron_prediction(down-errors, muon, tau) < electron < predicted
    for _ in range(54):
        middle = (left+right)/2
        if electron_prediction(down-middle*errors, muon, tau) > electron:
            left = middle
        else:
            right = middle
    adjusted = down - right*errors
    print(f'Box witness with down inputs {adjusted} ({right:.7f} marginal errors below central)')
    sparse_witness(adjusted, LEPTONS)
    least_strength_witness(adjusted, LEPTONS)
    check_quark_matching(adjusted)

    low, _ = current_bounds(down[2]-errors[2], muon+LEPTON_ERRORS[1], tau+LEPTON_ERRORS[2])
    high = (down[2]+errors[2]) / (tau-LEPTON_ERRORS[2])
    print(f'  current bounds allowing the full marginal box [{low:.7f}, {high:.7f}]')


if __name__ == '__main__':
    main()
