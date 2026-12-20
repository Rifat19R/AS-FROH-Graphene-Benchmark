"""Synthetic unit tests for the AS-FROH predictor (SYNTHETIC - not physics evidence)."""
import numpy as np

from src.asfroh import as_froh_predict

rng = np.random.default_rng(7)
N, NB = 200, 8


def rand_orth(n, k):
    q, _ = np.linalg.qr(rng.standard_normal((n, k)) + 1j * rng.standard_normal((n, k)))
    return q


def anchors(eps=1e-3):
    C0 = rand_orth(N, NB)
    D = rng.standard_normal((N, NB)) + 1j * rng.standard_normal((N, NB))
    C1, _ = np.linalg.qr(C0 + eps * D)
    e0 = np.sort(-1.0 - rng.random(NB))
    e1 = np.sort(e0 + 0.01 * rng.standard_normal(NB))
    return C0, C1, e0, e1


def test_endpoint_alpha0_recovers_anchor0():
    C0, C1, e0, e1 = anchors()
    assert np.allclose(as_froh_predict(C0, C1, e0, e1, alpha=0.0), e0, atol=1e-10)


def test_endpoint_alpha1_recovers_anchor1():
    C0, C1, e0, e1 = anchors()
    assert np.allclose(as_froh_predict(C0, C1, e0, e1, alpha=1.0), np.sort(e1), atol=1e-10)


def test_gauge_invariance_within_anchor_subspace():
    C0, C1, e0, e1 = anchors()
    p = as_froh_predict(C0, C1, e0, e1)
    # per-state phase gauge (keeps diag(e) consistent)
    ph = np.exp(1j * rng.random(NB) * 2 * np.pi)
    p2 = as_froh_predict(C0 * ph, C1 * ph[::-1].conj(), e0, e1)
    assert np.allclose(p, p2, atol=1e-10)


def test_identical_anchors_give_rank8_basis_and_persistence():
    C0, _, e0, _ = anchors()
    p, info = as_froh_predict(C0, C0, e0, e0, return_all=True)
    assert info["q"] == NB and np.allclose(p, e0, atol=1e-10)


def test_positive_energies_expose_zero_fill_placeholders():
    """Documents the known limitation: if occupied levels lie above E=0 the lowest-8
    selection returns zero-energy placeholders (not shift-covariant)."""
    C0, C1, e0, e1 = anchors()
    p = as_froh_predict(C0, C1, e0 + 5.0, e1 + 5.0)
    assert np.max(np.abs(p)) < 0.1  # near-zero placeholders selected, physical levels are ~+3-4 eV


if __name__ == "__main__":
    import sys
    fails = 0
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            try:
                fn()
                print("PASS", name)
            except AssertionError as e:
                fails += 1
                print("FAIL", name, e)
    sys.exit(1 if fails else 0)
