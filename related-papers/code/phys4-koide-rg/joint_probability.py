#!/usr/bin/env python3
"""
joint_probability.py — The real LEE test.

Question: if you draw 9 random masses (3 "leptons" + 6 "quarks"),
what's the probability that BOTH:
  - the 3 leptons satisfy |K - 2/3| < threshold
  - some quark triple (direct or inverse, any signs) satisfies |K - 2/3| < threshold

This is the joint probability for TWO INDEPENDENT Koide relations
from DISJOINT mass sets. This is what makes the SM special.
"""
import numpy as np
from itertools import combinations

def best_koide_3(m1, m2, m3):
    """Best |K - 2/3| over 4 sign patterns for a single triple."""
    sq1, sq2, sq3 = np.sqrt(m1), np.sqrt(m2), np.sqrt(m3)
    num = m1 + m2 + m3
    best = np.inf
    for s2 in [1, -1]:
        for s3 in [1, -1]:
            den = (sq1 + s2*sq2 + s3*sq3)**2
            if den > 1e-30:
                K = num / den
                d = abs(K - 2/3)
                if d < best:
                    best = d
    return best

def best_koide_6q(masses_6):
    """Best |K - 2/3| over all C(6,3)×4 triples + inverses for 6 quarks."""
    best = np.inf
    for idx in combinations(range(6), 3):
        m1, m2, m3 = masses_6[idx[0]], masses_6[idx[1]], masses_6[idx[2]]
        # Direct
        d = best_koide_3(m1, m2, m3)
        if d < best: best = d
        # Inverse
        d = best_koide_3(1/m1, 1/m2, 1/m3)
        if d < best: best = d
    return best

# SM values
sm_lep = np.array([2.777e-6, 5.850e-4, 0.9938e-2])  # e, mu, tau
sm_quarks = np.array([7.04e-6, 3.56e-3, 0.967, 1.54e-5, 3.06e-4, 1.630e-2])  # u,c,t,d,s,b

sm_lep_delta = best_koide_3(*sm_lep) / (2/3) * 100
sm_quark_delta = best_koide_6q(sm_quarks) / (2/3) * 100
print(f"SM lepton Koide: best |δ| = {sm_lep_delta:.4f}%")
print(f"SM quark Koide:  best |δ| = {sm_quark_delta:.4f}%")

# === Monte Carlo ===
N = 1_000_000
rng = np.random.default_rng(42)

thresholds_lep = [0.2, 0.5, 1.0, 2.0, 5.0]
thresholds_quark = [0.001, 0.01, 0.05, 0.1, 0.2, 0.5, 1.0]

for dist_name, gen_lep, gen_quark in [
    ("log-uniform[-6,0]",
     lambda: 10**(rng.uniform(-6, 0, 3)),
     lambda: 10**(rng.uniform(-6, 0, 6))),
    ("SM-like (±1 dex)",
     lambda: sm_lep * 10**(rng.normal(0, 1.0, 3)),
     lambda: sm_quarks * 10**(rng.normal(0, 1.0, 6))),
    ("SM-like (±0.5 dex)",
     lambda: sm_lep * 10**(rng.normal(0, 0.5, 3)),
     lambda: sm_quarks * 10**(rng.normal(0, 0.5, 6))),
]:
    print(f"\n{'='*70}")
    print(f"Distribution: {dist_name} ({N:,} trials)")
    print(f"{'='*70}")

    lep_deltas = np.zeros(N)
    quark_deltas = np.zeros(N)

    for i in range(N):
        lep = gen_lep()
        quarks = gen_quark()
        lep_deltas[i] = best_koide_3(*lep) / (2/3) * 100
        quark_deltas[i] = best_koide_6q(quarks) / (2/3) * 100
        if i % 200000 == 0 and i > 0:
            print(f"  {i:,} done...")

    # Individual probabilities
    print(f"\n  Lepton (3 masses, 4 sign patterns):")
    for t in thresholds_lep:
        p = np.mean(lep_deltas < t)
        print(f"    P(|δ_lep| < {t:.1f}%) = {p:.4f}")

    print(f"\n  Quarks (6 masses, C(6,3)×4 direct + C(6,3)×4 inverse = 160 trials):")
    for t in thresholds_quark:
        p = np.mean(quark_deltas < t)
        print(f"    P(|δ_quark| < {t:.3f}%) = {p:.6f}" +
              (f" = 1/{1/p:.0f}" if p > 0 else ""))

    # JOINT probability
    print(f"\n  JOINT (both lepton AND quark from independent masses):")
    for tl in [0.2, 0.5, 1.0, 2.0]:
        for tq in [0.001, 0.01, 0.1, 0.2]:
            joint = np.mean((lep_deltas < tl) & (quark_deltas < tq))
            # Compare to product (independence check)
            prod = np.mean(lep_deltas < tl) * np.mean(quark_deltas < tq)
            if joint > 0 or prod > 1e-8:
                print(f"    P(|δ_lep|<{tl:.1f}% AND |δ_q|<{tq:.3f}%) = "
                      f"{joint:.6f}  (indep: {prod:.6f})" +
                      (f"  = 1/{1/joint:.0f}" if joint > 0 else ""))

    # SM-specific: P(lep < 0.18% AND quark < 0.11%)
    # (SM values: lep=0.176%, quark=0.108%)
    joint_sm = np.mean((lep_deltas < 0.18) & (quark_deltas < 0.11))
    print(f"\n  >>> SM-like joint: P(|δ_lep|<0.18% AND |δ_q|<0.11%) = {joint_sm:.6f}" +
          (f" = 1/{1/joint_sm:.0f}" if joint_sm > 0 else " < 1/10^6"))

# === Plot ===
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 3, figsize=(16, 5))

# Regenerate for plotting
for ax_idx, (dist_name, gen_lep, gen_quark) in enumerate([
    ("log-uniform[-6,0]",
     lambda: 10**(rng.uniform(-6, 0, 3)),
     lambda: 10**(rng.uniform(-6, 0, 6))),
    ("SM-like (±1 dex)",
     lambda: sm_lep * 10**(rng.normal(0, 1.0, 3)),
     lambda: sm_quarks * 10**(rng.normal(0, 1.0, 6))),
    ("SM-like (±0.5 dex)",
     lambda: sm_lep * 10**(rng.normal(0, 0.5, 3)),
     lambda: sm_quarks * 10**(rng.normal(0, 0.5, 6))),
]):
    Nplot = 200000
    ld = np.zeros(Nplot)
    qd = np.zeros(Nplot)
    for i in range(Nplot):
        ld[i] = best_koide_3(*gen_lep()) / (2/3) * 100
        qd[i] = best_koide_6q(gen_quark()) / (2/3) * 100

    ax = axes[ax_idx]
    ax.scatter(ld, qd, s=0.3, alpha=0.05, color='steelblue', rasterized=True)
    ax.axvline(0.176, color='blue', linewidth=2, label='SM leptons')
    ax.axhline(0.108, color='red', linewidth=2, label='SM quarks')
    ax.plot(0.176, 0.108, '*', color='gold', markersize=15, markeredgecolor='black',
            markeredgewidth=1, zorder=10, label='SM')
    ax.set_xscale('log')
    ax.set_yscale('log')
    ax.set_xlabel(r'Best lepton $|\delta|$ (%)', fontsize=11)
    ax.set_ylabel(r'Best quark $|\delta|$ (%)', fontsize=11)
    ax.set_title(dist_name, fontsize=11)
    ax.legend(fontsize=8, loc='upper right')
    ax.set_xlim(0.01, 100)
    ax.set_ylim(0.001, 100)

plt.suptitle('Joint Koide: lepton vs quark (independent masses)', fontsize=13)
plt.tight_layout()
plt.savefig('figures/joint_probability.pdf', dpi=300, bbox_inches='tight')
plt.savefig('figures/joint_probability.png', dpi=150, bbox_inches='tight')
print("\nSaved figures/joint_probability.{pdf,png}")
