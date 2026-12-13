#!/usr/bin/env python3
"""
exhaustive_koide_scan.py — Exhaustive scan of ALL Koide tuples at AHS scales.

Tests every combination of:
  - 6 quarks: u, d, s, c, b, t
  - 3 leptons: e, μ, τ
  - Inverse masses: 1/m
  - Signed roots: all 2³ = 8 sign patterns
  - u → 0 limit
  - Chiral sum: u+d as single entry
  - Mixed quark-lepton tuples

Uses AHS Table 2 (MS-bar Yukawa couplings at 4 scales).
Filters for |δ| < 5% at ANY scale.
"""
import numpy as np
from itertools import combinations, product

def koide_signed(masses, signs):
    """K = Σm / (Σ s_i √m_i)² with signs s_i = ±1."""
    m = np.array(masses, dtype=float)
    s = np.array(signs, dtype=float)
    num = np.sum(m)
    den = np.sum(s * np.sqrt(np.abs(m)))**2
    if den < 1e-30:
        return np.inf
    return num / den

def pct(K):
    return (K - 2/3) / (2/3) * 100

# === AHS Table 2: SM MS-bar Yukawa couplings ===
scales = ['M_Z', '1 TeV', '10 TeV', '10^7 GeV']
scale_vals = [91.2, 1e3, 1e4, 1e7]

particles = {
    'u':   [7.04e-6, 5.54e-6, 4.39e-6, 2.87e-6],
    'c':   [3.56e-3, 2.80e-3, 2.22e-3, 1.45e-3],
    't':   [0.967,   0.788,   0.646,   0.445],
    'd':   [1.54e-5, 1.22e-5, 0.97e-5, 0.65e-5],
    's':   [3.06e-4, 2.42e-4, 1.93e-4, 1.29e-4],
    'b':   [1.630e-2, 1.246e-2, 0.961e-2, 0.606e-2],
    'e':   [2.777e-6, 2.849e-6, 2.868e-6, 2.694e-6],
    'μ':   [5.850e-4, 6.002e-4, 6.033e-4, 5.675e-4],
    'τ':   [0.9938e-2, 1.0196e-2, 1.0248e-2, 0.9639e-2],
}

# Also define composite entries
particles['u+d'] = [particles['u'][i] + particles['d'][i] for i in range(4)]
particles['0']   = [0, 0, 0, 0]  # u → 0 limit

# Build list of all mass entries: direct and inverse
entries_direct = []
entries_inverse = []

# Direct masses (quarks + leptons + composites)
for name in ['u', 'c', 't', 'd', 's', 'b', 'e', 'μ', 'τ', 'u+d', '0']:
    entries_direct.append((name, particles[name]))

# Inverse masses (quarks + leptons, not 0)
for name in ['u', 'c', 't', 'd', 's', 'b', 'e', 'μ', 'τ', 'u+d']:
    inv_vals = [1.0/v if v > 0 else np.inf for v in particles[name]]
    if not any(np.isinf(v) for v in inv_vals):
        entries_inverse.append(('1/'+name, inv_vals))

all_entries = entries_direct + entries_inverse

# Sign patterns for 3 entries (exclude all-negative = same as all-positive)
sign_patterns = []
for s1, s2, s3 in product([1, -1], repeat=3):
    # (s1,s2,s3) and (-s1,-s2,-s3) give same K, so keep only s1=+1
    if s1 == 1:
        sign_patterns.append((s1, s2, s3))

print("=" * 100)
print("EXHAUSTIVE KOIDE TUPLE SCAN (AHS running, MS-bar)")
print(f"Total entries: {len(all_entries)} | Combinations of 3: {len(all_entries)*(len(all_entries)-1)*(len(all_entries)-2)//6}")
print(f"Sign patterns per tuple: {len(sign_patterns)}")
print("=" * 100)

# Collect interesting results
results = []

def has_mixed_direct_inverse(n1, n2, n3):
    """Reject tuples that mix direct masses and inverse masses."""
    inv = [nm.startswith('1/') for nm in [n1, n2, n3]]
    if any(inv) and not all(inv):
        return True
    bases = [nm.replace('1/','') for nm in [n1, n2, n3]]
    return len(bases) != len(set(bases))

skipped = 0
for idx_combo, (e1, e2, e3) in enumerate(combinations(range(len(all_entries)), 3)):
    n1, v1 = all_entries[e1]
    n2, v2 = all_entries[e2]
    n3, v3 = all_entries[e3]

    if has_mixed_direct_inverse(n1, n2, n3):
        skipped += 1
        continue

    # Skip if any mass is exactly 0 and appears in non-zero-capable slot
    has_zero = ('0' in [n1, n2, n3])

    for signs in sign_patterns:
        s1, s2, s3 = signs

        # For zero entry, sign doesn't matter — skip redundant
        if n1 == '0' and s1 == -1: continue
        if n2 == '0' and s2 == -1: continue
        if n3 == '0' and s3 == -1: continue

        ks = []
        valid = True
        for i in range(4):
            m = [v1[i], v2[i], v3[i]]
            # Skip if any mass is inf
            if any(np.isinf(x) for x in m):
                valid = False
                break
            K = koide_signed(m, [s1, s2, s3])
            if np.isinf(K) or np.isnan(K):
                valid = False
                break
            ks.append(K)

        if not valid:
            continue

        # Check if any scale has |δ| < 5%
        best_idx = min(range(4), key=lambda j: abs(ks[j] - 2/3))
        best_K = ks[best_idx]
        best_delta = pct(best_K)

        if abs(best_delta) < 5.0:
            sign_str = f"({'+' if s1>0 else '-'},{'+' if s2>0 else '-'},{'+' if s3>0 else '-'})"
            name = f"K({n1},{n2},{n3}) {sign_str}"
            results.append((name, ks, best_delta, scales[best_idx]))

# Sort by best |δ|
results.sort(key=lambda x: abs(x[2]))

# Print top results
print(f"\n{'Tuple':55s}", end="")
for s in scales:
    print(f"  {s:>10s}", end="")
print(f"   {'best δ%':>12s}")
print("-" * 120)

for name, ks, best_d, best_sc in results[:80]:  # top 80
    print(f"{name:55s}", end="")
    for k in ks:
        print(f"  {pct(k):+10.4f}%", end="")
    print(f"   {best_d:+.4f}% @ {best_sc}")

# Separate by category
print("\n" + "=" * 100)
print(f"TOTAL INTERESTING TUPLES (|δ| < 5%): {len(results)}")
print("=" * 100)

# Category breakdown
cats = {
    'direct quarks only': [],
    'inverse quarks only': [],
    'mixed direct/inverse quarks': [],
    'leptons only': [],
    'mixed quarks+leptons': [],
    'with zero or u+d': [],
}

for name, ks, best_d, best_sc in results:
    has_lep = any(x in name for x in ['e,', ',e)', 'μ', 'τ'])
    has_inv = '1/' in name
    has_dir_q = any(x in name for x in ['u,', 'c,', 't,', 'd,', 's,', 'b,',
                                          ',u)', ',c)', ',t)', ',d)', ',s)', ',b)',
                                          '(u,', '(c,', '(t,', '(d,', '(s,', '(b,'])
    has_zero_ud = '0' in name or 'u+d' in name

    if has_zero_ud:
        cats['with zero or u+d'].append((name, best_d, best_sc))
    elif has_lep and has_dir_q:
        cats['mixed quarks+leptons'].append((name, best_d, best_sc))
    elif has_lep and not has_dir_q:
        cats['leptons only'].append((name, best_d, best_sc))
    elif has_inv and has_dir_q:
        cats['mixed direct/inverse quarks'].append((name, best_d, best_sc))
    elif has_inv:
        cats['inverse quarks only'].append((name, best_d, best_sc))
    else:
        cats['direct quarks only'].append((name, best_d, best_sc))

for cat, items in cats.items():
    if items:
        print(f"\n--- {cat} ({len(items)} tuples) ---")
        for name, bd, bs in sorted(items, key=lambda x: abs(x[1]))[:15]:
            print(f"  {name:55s}  δ = {bd:+.4f}% at {bs}")

# === DETAILED: tuples with |δ| < 1% ===
print("\n" + "=" * 100)
print("DETAILED: Tuples with |δ| < 1% at any scale")
print("=" * 100)

for name, ks, best_d, best_sc in results:
    if abs(best_d) < 1.0:
        print(f"\n  {name}:")
        for i in range(4):
            K = ks[i]
            print(f"    μ = {scales[i]:>10s}: K = {K:.8f}  ⟨z²⟩/z₀² = {3*K-1:.6f}  δ = {pct(K):+.4f}%")

# === Also check the "crossing" — does δ change sign? ===
print("\n" + "=" * 100)
print("TUPLES THAT CROSS K = 2/3 (sign change in δ between scales)")
print("=" * 100)
for name, ks, best_d, best_sc in results:
    for i in range(3):
        if (ks[i] - 2/3) * (ks[i+1] - 2/3) < 0:
            # Linear interpolation for crossing scale
            t1 = np.log(scale_vals[i])
            t2 = np.log(scale_vals[i+1])
            f1 = ks[i] - 2/3
            f2 = ks[i+1] - 2/3
            t_cross = t1 - f1 * (t2 - t1) / (f2 - f1)
            mu_cross = np.exp(t_cross)
            print(f"  {name:55s}  crosses at μ ≈ {mu_cross:.0f} GeV  "
                  f"(between {scales[i]} and {scales[i+1]})")
            break
