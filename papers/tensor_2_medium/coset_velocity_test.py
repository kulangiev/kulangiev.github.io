"""
coset_velocity_test.py

Test of the claim (findings sec.12/13):
    "Goldstone velocities are equal  <=>  the coset G/H is irreducible under H"

Method: the quadratic Goldstone Lagrangian is
    L = (1/2) K_ab d_t pi^a d_t pi^b  -  (1/2) M_{ai,bj} d_i pi^a d_j pi^b
K and M must be H-invariant.  The number of independent velocities is set by
the number of H-invariant structures in M, not by irreducibility per se.

Two cases are compared:
  UNLOCKED : rotations of space SO(3)_space are an independent group from the
             internal H acting on the coset index.  (background space exists)
  LOCKED   : one single SO(3) acts on BOTH the coset index and the spatial
             index.  (pregeometric / matrix realization: emergent space
             inherits its rotations from the internal group -- there is no
             other group available)

Output: invariant counts, dispersion eigenvalues, and a plot.
"""

import numpy as np
import itertools
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

OUTDIR = os.path.dirname(os.path.abspath(__file__))

# ----------------------------------------------------------------------
# SO(3) generators in the spin-1 (vector) and spin-2 (sym traceless) reps
# ----------------------------------------------------------------------
def eps():
    e = np.zeros((3, 3, 3))
    for i, j, k in itertools.permutations(range(3)):
        s = np.sign(np.linalg.det(np.eye(3)[[i, j, k]]))
        e[i, j, k] = s
    return e

EPS = eps()

def gen_spin1():
    """(L_k)_{ij} = -eps_{kij}"""
    return [-EPS[k] for k in range(3)]

def basis_spin2():
    """orthonormal basis of symmetric traceless 3x3 under <A,B> = tr(A B)"""
    B = []
    B.append(np.diag([1, -1, 0]) / np.sqrt(2))
    B.append(np.diag([1, 1, -2]) / np.sqrt(6))
    for (i, j) in [(0, 1), (0, 2), (1, 2)]:
        M = np.zeros((3, 3)); M[i, j] = M[j, i] = 1 / np.sqrt(2)
        B.append(M)
    return B

def gen_spin2():
    L1 = gen_spin1()
    B = basis_spin2()
    G = []
    for k in range(3):
        g = np.zeros((5, 5))
        for n, En in enumerate(B):
            dE = L1[k] @ En + En @ L1[k].T      # two-slot action = [L,E]
            for m, Em in enumerate(B):
                g[m, n] = np.trace(Em @ dE)
        G.append(g)
    return G

REPS = {1: (3, gen_spin1()), 2: (5, gen_spin2())}

# ----------------------------------------------------------------------
# Count invariant structures in M_{ai,bj}, symmetric under (ai)<->(bj)
# ----------------------------------------------------------------------
def invariant_count(spin, locked, return_basis=False):
    dR, GR = REPS[spin]
    GV = gen_spin1()
    shape = (dR, 3, dR, 3)
    N = dR * 3 * dR * 3

    rows = []

    def slot_action(Gset_R, Gset_V, use_R, use_V, k):
        """linear map on M implementing the generator k on selected slots"""
        A = np.zeros((N, N))
        for idx in np.ndindex(*shape):
            a, i, b, j = idx
            row = np.ravel_multi_index(idx, shape)
            if use_R:
                for ap in range(dR):
                    A[row, np.ravel_multi_index((ap, i, b, j), shape)] += Gset_R[k][a, ap]
                for bp in range(dR):
                    A[row, np.ravel_multi_index((a, i, bp, j), shape)] += Gset_R[k][b, bp]
            if use_V:
                for ip in range(3):
                    A[row, np.ravel_multi_index((a, ip, b, j), shape)] += Gset_V[k][i, ip]
                for jp in range(3):
                    A[row, np.ravel_multi_index((a, i, b, jp), shape)] += Gset_V[k][j, jp]
        return A

    if locked:
        # one group acts on all four slots
        for k in range(3):
            rows.append(slot_action(GR, GV, True, True, k))
    else:
        # internal group on (a,b) only; spatial group on (i,j) only
        for k in range(3):
            rows.append(slot_action(GR, GV, True, False, k))
            rows.append(slot_action(GR, GV, False, True, k))

    # exchange symmetry M[a,i,b,j] = M[b,j,a,i]
    S = np.zeros((N, N))
    for idx in np.ndindex(*shape):
        a, i, b, j = idx
        row = np.ravel_multi_index(idx, shape)
        S[row, row] += 1
        S[row, np.ravel_multi_index((b, j, a, i), shape)] -= 1
    rows.append(S)

    A = np.vstack(rows)
    u, s, vt = np.linalg.svd(A)
    tol = 1e-9 * max(A.shape)
    null = vt[np.sum(s > tol):]
    if return_basis:
        return null.shape[0], [v.reshape(shape) for v in null]
    return null.shape[0]

# ----------------------------------------------------------------------
# Dispersion: omega^2 eigenvalues of M(k)_ab = M_{ai,bj} k_i k_j  (K = delta)
# ----------------------------------------------------------------------
def velocities(Mbasis, coeffs, khat):
    M = sum(c * B for c, B in zip(coeffs, Mbasis))
    Mk = np.einsum("aibj,i,j->ab", M, khat, khat)
    Mk = 0.5 * (Mk + Mk.T)
    return np.sort(np.linalg.eigvalsh(Mk))

# ----------------------------------------------------------------------
def main():
    print("=" * 68)
    print("invariant structures in M_{ai,bj}")
    print("=" * 68)
    print(f"{'coset spin':>12} | {'unlocked':>9} | {'locked':>7}")
    for spin in (1, 2):
        nu = invariant_count(spin, locked=False)
        nl = invariant_count(spin, locked=True)
        print(f"{spin:>12} | {nu:>9} | {nl:>7}")

    print()
    print("=" * 68)
    print("distinct velocities (generic coefficients), several k directions")
    print("=" * 68)
    rng = np.random.default_rng(7)
    dirs = [np.array([0, 0, 1.0]),
            np.array([1, 0, 0.0]),
            np.array([1, 1, 1.0]) / np.sqrt(3),
            rng.normal(size=3)]
    dirs = [d / np.linalg.norm(d) for d in dirs]

    for spin in (1, 2):
        for locked in (False, True):
            n, basis = invariant_count(spin, locked, return_basis=True)
            c = rng.normal(size=n)
            allv = [velocities(basis, c, d) for d in dirs]
            uniq = np.unique(np.round(np.concatenate(allv), 8))
            tag = "LOCKED " if locked else "unlocked"
            print(f"spin {spin} {tag}: {n} invariants -> "
                  f"{len(uniq)} distinct omega^2/k^2  "
                  f"{np.round(uniq/uniq[-1], 4)}")

    # ------------------------------------------------------------------
    # plot: locked spin-1 coset, velocities vs the coefficient that
    # cannot be forbidden by any symmetry
    # ------------------------------------------------------------------
    n, basis = invariant_count(1, locked=True, return_basis=True)
    khat = np.array([0, 0, 1.0])
    ts = np.linspace(-1.0, 1.0, 400)
    base = np.zeros(n); base[0] = 1.0
    curves = []
    for t in ts:
        c = base + t * np.array([0.0] + [1.0] * (n - 1)) / max(n - 1, 1)
        curves.append(velocities(basis, c, khat))
    curves = np.array(curves)

    plt.figure(figsize=(7, 4.2))
    for m in range(curves.shape[1]):
        plt.plot(ts, curves[:, m], lw=1.8)
    plt.axhline(0, color="k", lw=0.6)
    plt.xlabel("coefficient of the locked (delta_ai delta_bj) structures")
    plt.ylabel(r"$\omega^2/k^2$")
    plt.title("locked SO(3), spin-1 coset (irreducible): velocities still split")
    plt.grid(alpha=0.3)
    plt.tight_layout()
    out = os.path.join(OUTDIR, "coset_velocity_split.png")
    plt.savefig(out, dpi=150)
    print(f"\nplot saved: {out}")

if __name__ == "__main__":
    main()
