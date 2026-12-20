"""Anchor-only numerical predictor extracted from the archived implementation."""
import numpy as np

NB = 8
ALPHA = -4.0
SV_THRESHOLD = 1e-10

def as_froh_predict(C0, C1, e0, e1, alpha=ALPHA, thr=SV_THRESHOLD, nb=NB,
                    return_all=False):
    """AS-FROH inference (anchor-only).

    B   = left singular vectors of [C0 C1] with s > thr
    H_a = X_a^H diag(e_a) X_a,   X_a = C_a^H B
    H^  = H0 + alpha (H1 - H0), Hermitised; prediction = lowest nb eigenvalues.
    """
    U, s, _ = np.linalg.svd(np.hstack([C0, C1]), full_matrices=False)
    B = U[:, s > thr]
    X0, X1 = C0.conj().T @ B, C1.conj().T @ B
    H0 = X0.conj().T @ np.diag(e0) @ X0
    H1 = X1.conj().T @ np.diag(e1) @ X1
    H_hat = H0 + alpha * (H1 - H0)
    H_hat = 0.5 * (H_hat + H_hat.conj().T)
    w = np.sort(np.linalg.eigvalsh(H_hat))
    if return_all:
        return w[:nb], dict(s=s, q=int(B.shape[1]), eig_all=w, B=B, X0=X0, X1=X1)
    return w[:nb]


def rmse_mev(a, b) -> float:
    return float(np.sqrt(np.mean((np.asarray(a) - np.asarray(b)) ** 2)) * 1000.0)

