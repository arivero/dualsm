#!/usr/bin/env python3
"""
koide_tuples_scan.py — Systematic scan of Koide tuples including:
- Standard and inverse tuples
- Signed roots (±√m)
- Chiral combinations (m_u + m_d as a single entry)
- The limit u → 0

Uses AHS running Yukawa data at 4 scales.
"""
import numpy as np

def koide_signed(masses, signs):
    """K = Σm / (Σ s_i √m_i)²  with signs s_i = ±1."""
    m = np.array(masses, dtype=float)
    s = np.array(signs, dtype=float)
    num = np.sum(m)
    den = np.sum(s * np.sqrt(m))**2
    if den < 1e-30:
        return np.inf
    return num / den

def z_ratio(K):
    """⟨z²⟩/z₀² = 3K - 1. Equals 1 at Koide."""
    return 3*K - 1

def pct(K):
    """Percentage deviation of K from 2/3."""
    return (K - 2/3) / (2/3) * 100

# === AHS Table 2: SM MS-bar Yukawa couplings ===
scales = ['M_Z', '1 TeV', '10 TeV', '10^7 GeV']
scales_gev = [91.2, 1e3, 1e4, 1e7]

yu = [7.04e-6, 5.54e-6, 4.39e-6, 2.87e-6]
yc = [3.56e-3, 2.80e-3, 2.22e-3, 1.45e-3]
yt = [0.967, 0.788, 0.646, 0.445]
yd = [1.54e-5, 1.22e-5, 0.97e-5, 0.65e-5]
ys = [3.06e-4, 2.42e-4, 1.93e-4, 1.29e-4]
yb = [1.630e-2, 1.246e-2, 0.961e-2, 0.606e-2]
ye = [2.777e-6, 2.849e-6, 2.868e-6, 2.694e-6]
ymu = [5.850e-4, 6.002e-4, 6.033e-4, 5.675e-4]
ytau = [0.9938e-2, 1.0196e-2, 1.0248e-2, 0.9639e-2]

# Masses proportional to Yukawas (v cancels in K)
# We can use Yukawas directly since K is scale-invariant in overall factor.

print("=" * 90)
print("SYSTEMATIC KOIDE TUPLE SCAN (AHS running, MS-bar)")
print("=" * 90)

# Define all tuples to test
# Format: (name, mass_func, sign_func)
# mass_func(i) returns 3 masses at scale index i
# sign_func returns 3 signs

tuples = []

# === LEPTONS ===
tuples.append(("K(e,μ,τ) [+,+,+]",
    lambda i: [ye[i], ymu[i], ytau[i]], [1,1,1]))

# === DOWN QUARKS (inverse) ===
tuples.append(("K⁻¹(d,s,b) [+,+,+]",
    lambda i: [1/yd[i], 1/ys[i], 1/yb[i]], [1,1,1]))

# === CHAIN: (t,b,c) ===
tuples.append(("K(t,b,c) [+,+,+]",
    lambda i: [yt[i], yb[i], yc[i]], [1,1,1]))

# === BRIDGE: (b,c,s) signed ===
tuples.append(("K(b,c,s) [+,+,-]",
    lambda i: [yb[i], yc[i], ys[i]], [1,1,-1]))
tuples.append(("K(b,c,s) [+,+,+]",
    lambda i: [yb[i], yc[i], ys[i]], [1,1,1]))

# === INVERSE CHAIN: (1/s, 1/c, 1/t) ===
tuples.append(("K(1/s,1/c,1/t) [+,+,+]",
    lambda i: [1/ys[i], 1/yc[i], 1/yt[i]], [1,1,1]))
tuples.append(("K(1/s,1/c,1/t) [+,+,-]",
    lambda i: [1/ys[i], 1/yc[i], 1/yt[i]], [1,1,-1]))

# === (0, c, s) — u → 0 limit ===
tuples.append(("K(0,c,s) [0,+,+]",
    lambda i: [0, yc[i], ys[i]], [0,1,1]))

# === (u, c, s) with ±u ===
tuples.append(("K(u,c,s) [+,+,+]",
    lambda i: [yu[i], yc[i], ys[i]], [1,1,1]))
tuples.append(("K(u,c,s) [-,+,+]",
    lambda i: [yu[i], yc[i], ys[i]], [-1,1,1]))

# === (u, d, s) with ±u ===
tuples.append(("K(u,d,s) [+,+,+]",
    lambda i: [yu[i], yd[i], ys[i]], [1,1,1]))
tuples.append(("K(u,d,s) [-,+,+]",
    lambda i: [yu[i], yd[i], ys[i]], [-1,1,1]))

# === CHIRAL: (0, d+u, s) ===
tuples.append(("K(0,d+u,s) [0,+,+]",
    lambda i: [0, yd[i]+yu[i], ys[i]], [0,1,1]))

# === CHIRAL: (u, d+u, s) with ±u ===
tuples.append(("K(u,d+u,s) [+,+,+]",
    lambda i: [yu[i], yd[i]+yu[i], ys[i]], [1,1,1]))
tuples.append(("K(u,d+u,s) [-,+,+]",
    lambda i: [yu[i], yd[i]+yu[i], ys[i]], [-1,1,1]))

# === CHIRAL: (d, d+u, s) with ±d ===
tuples.append(("K(d,d+u,s) [+,+,+]",
    lambda i: [yd[i], yd[i]+yu[i], ys[i]], [1,1,1]))
tuples.append(("K(d,d+u,s) [-,+,+]",
    lambda i: [yd[i], yd[i]+yu[i], ys[i]], [-1,1,1]))

# === Print results ===
header = f"{'Tuple':40s}"
for s in scales:
    header += f"  {s:>10s}"
header += "   best δ%"
print(f"\n{header}")
print("-" * len(header))

interesting = []

for name, mfunc, signs in tuples:
    row = f"{name:40s}"
    ks = []
    for i in range(len(scales)):
        m = mfunc(i)
        K = koide_signed(m, signs)
        ks.append(K)
        row += f"  {pct(K):+10.4f}%"
    # Find best (closest to 0%)
    best = min(ks, key=lambda k: abs(k - 2/3))
    best_pct = pct(best)
    best_idx = ks.index(best)
    row += f"  {best_pct:+.4f}% @ {scales[best_idx]}"
    print(row)
    if abs(best_pct) < 2.0:
        interesting.append((name, best_pct, scales[best_idx]))

print("\n" + "=" * 90)
print("INTERESTING TUPLES (|δ| < 2%)")
print("=" * 90)
for name, bp, sc in sorted(interesting, key=lambda x: abs(x[1])):
    print(f"  {name:40s}  δ = {bp:+.4f}% at {sc}")

# === Detailed view of the most interesting ones ===
print("\n" + "=" * 90)
print("DETAILED: Best tuples")
print("=" * 90)

for name, mfunc, signs in tuples:
    ks = [koide_signed(mfunc(i), signs) for i in range(len(scales))]
    best_pct_val = min(abs(pct(k)) for k in ks)
    if best_pct_val < 2.0:
        print(f"\n  {name}:")
        for i, s in enumerate(scales):
            m = mfunc(i)
            K = ks[i]
            print(f"    μ = {s:>10s}: K = {K:.8f}  ⟨z²⟩/z₀² = {z_ratio(K):.6f}  δ = {pct(K):+.4f}%")
            # Also show the masses
            ms = [f"{x:.4e}" for x in m]
            print(f"      masses: {ms}")

# === Special check: does (1/s, 1/c, 1/t)[+,+,-] match (0, c, s)? ===
print("\n" + "=" * 90)
print("COMPARISON: (1/s, 1/c, 1/t)[+,+,-] vs (0, c, s)")
print("=" * 90)
for i, s in enumerate(scales):
    K1 = koide_signed([1/ys[i], 1/yc[i], 1/yt[i]], [1,1,-1])
    K2 = koide_signed([0, yc[i], ys[i]], [0,1,1])
    # Also (0, 1/c, 1/s)[0,+,+] — the true limit
    K3 = koide_signed([0, 1/yc[i], 1/ys[i]], [0,1,1])
    print(f"  μ = {s:>10s}: K(1/s,1/c,1/t)[+,+,-] = {K1:.6f}  "
          f"K(0,c,s) = {K2:.6f}  K(0,1/c,1/s) = {K3:.6f}")
